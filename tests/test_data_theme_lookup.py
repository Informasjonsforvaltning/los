"""Check the published lookup against the decisions in issue 474."""

import csv
from io import StringIO
from pathlib import Path
import unittest

from rdflib import Graph, Namespace
from rdflib.namespace import SKOS

from scripts.data_theme_lookup import data_theme_csv


DATA = Path(__file__).resolve().parents[1] / "data"
LOS = Namespace("https://id.norge.no/los/")
EU = Namespace("http://publications.europa.eu/resource/authority/data-theme/")


class DataThemeLookupTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = Graph().parse(DATA / "los.ttl", format="turtle")
        with (DATA / "los-data-theme.csv").open(encoding="utf-8", newline="") as table:
            cls.rows = list(csv.DictReader(table))

    def suggestions(self, code):
        return {(r["data_theme_uri"], r["kilde_los_id"]) for r in self.rows if r["los_id"] == code}

    def test_direct_mappings(self):
        groups = {
            "GOVE": (
                "020002", "020023", "020024", "020025", "020026",
                "050002", "050029", "050047", "110011", "110022", "110015",
            ),
            "SOCI": ("010003", "030003", "030017", "120002", "160004"),
            "JUST": ("020028", "020029", "020031", "050005", "050008", "050035", "050037", "090038"),
            "EDUC": (
                "060021", "060045", "060046", "060047",
                "060048", "060049", "060050", "060051", "060052", "060053", "080001", "120015",
            ),
            "ECON": ("090037", "110009", "110023", "110029", "110030", "110031"),
            "AGRI": ("140011",),
            "TRAN": ("090036", "130001"),
            "HEAL": (
                "040002", "040007", "040008", "040045", "040054",
                "040084", "040090", "040091", "040092", "040093",
                "040099", "040100", "040101",
            ),
        }
        for theme, codes in groups.items():
            for code in codes:
                with self.subTest(code=code):
                    self.assertIn((LOS[code], SKOS.broadMatch, EU[theme]), self.graph)
                    self.assertEqual(self.suggestions(code), {(str(EU[theme]), code)})

    def test_suggestions_through_the_hierarchy(self):
        groups = (
            ("050005", "JUST", ("050042", "050043", "050044", "050045")),
            ("050037", "JUST", ("050038", "050039")),
            ("050047", "GOVE", ("050048", "050049", "050050")),
            ("140011", "AGRI", ("140012", "140037", "140038", "140039")),
            ("040007", "HEAL", ("040074", "040075", "040076", "040085", "040086", "040089")),
            ("040002", "HEAL", ("040018", "040020", "040021", "040065", "040087", "040088")),
        )
        for source, theme, codes in groups:
            for code in codes:
                with self.subTest(code=code):
                    self.assertEqual(self.suggestions(code), {(str(EU[theme]), source)})
                    self.assertNotIn((LOS[code], SKOS.broadMatch, EU[theme]), self.graph)

    def assert_branch_suggestions(self, source, theme):
        """Check that only the root maps directly and every topic gets exactly one suggestion."""
        parent = LOS[source]
        branch = set(self.graph.transitive_subjects(SKOS.broader, parent))
        for topic in branch - {parent}:
            self.assertNotIn((topic, SKOS.broadMatch, theme), self.graph)
        rows = [
            (LOS[row["los_id"]], row["data_theme_uri"], row["kilde_los_id"])
            for row in self.rows if LOS[row["los_id"]] in branch or row["kilde_los_id"] == source
        ]
        self.assertCountEqual(rows, [(topic, str(theme), source) for topic in branch])
        return branch

    def test_transport_suggestions_follow_the_hierarchy(self):
        branch = self.assert_branch_suggestions("130001", EU.TRAN)
        self.assertIn(LOS["130065"], branch)  # Ruteplanlegging for bil
        self.assertIn(LOS["150004"], branch)  # Vegnett has an ID from Infrastruktur.

        # The link from Fiskefartøy must not transfer TRAN to Fiskeri og havbruk.
        self.assertIn((LOS["130042"], SKOS.related, LOS["140016"]), self.graph)
        self.assertEqual(self.suggestions("140016"), {(str(EU.AGRI), "140011")})

    def test_education_suggestions_follow_the_hierarchy(self):
        branch = self.assert_branch_suggestions("080001", EU.EDUC)
        for code in ("080037", "080048", "080049", "080064", "080111"):
            self.assertIn(LOS[code], branch)

        # Related topics outside the education hierarchy keep their own suggestions.
        for inside, outside in (("080015", "120051"), ("080110", "010014"), ("080049", "060004")):
            self.assertIn((LOS[inside], SKOS.related, LOS[outside]), self.graph)
            self.assertNotIn((str(EU.EDUC), "080001"), self.suggestions(outside))
        self.assertEqual(self.suggestions("120051"), {(str(EU.SOCI), "120002")})
        self.assertNotIn(str(EU.EDUC), {uri for uri, _ in self.suggestions("010014")})

    def test_folk_high_school_and_municipal_school_of_arts(self):
        parent, retired = LOS["080001"], LOS["080008"]
        self.assertNotIn(retired, self.graph.all_nodes())
        self.assertFalse(self.suggestions("080008"))
        for code, collection in (("080048", "003"), ("080049", "001")):
            topic = LOS[code]
            self.assertEqual(set(self.graph.objects(topic, SKOS.broader)), {parent})
            self.assertIn((parent, SKOS.narrower, topic), self.graph)
            self.assertIn((LOS[collection], SKOS.member, topic), self.graph)
        self.assertIn((LOS["060004"], SKOS.related, LOS["080049"]), self.graph)
        self.assertNotIn((LOS["080048"], SKOS.related, LOS["120015"]), self.graph)

    def test_estate_topics_share_one_direct_just_mapping(self):
        source = "050008"
        parent = LOS[source]
        children = {"050033", "050034", "050051", "050052", "050053", "050054"}
        self.assertEqual(set(self.graph.objects(parent, SKOS.narrower)), {LOS[c] for c in children})
        self.assertEqual(set(self.graph.objects(parent, SKOS.broadMatch)), {EU.JUST})
        for code in children:
            with self.subTest(code=code):
                self.assertEqual(set(self.graph.objects(LOS[code], SKOS.broader)), {parent})
                self.assertNotIn((LOS[code], SKOS.broadMatch, EU.JUST), self.graph)

        branch = children | {source}
        rows = [
            (row["los_id"], row["data_theme_uri"], row["kilde_los_id"])
            for row in self.rows if row["los_id"] in branch or row["kilde_los_id"] == source
        ]
        self.assertCountEqual(rows, [(code, str(EU.JUST), source) for code in branch])

    def test_only_postal_address_inherits_from_population_registration(self):
        self.assertEqual(set(self.graph.objects(LOS["050046"], SKOS.broader)), {LOS["050002"]})
        self.assertFalse(list(self.graph.objects(LOS["050046"], SKOS.broadMatch)))
        self.assertEqual(self.suggestions("050046"), {(str(EU.GOVE), "050002")})
        self.assertEqual(
            {row["los_id"] for row in self.rows if row["kilde_los_id"] == "050002"},
            {"050002", "050046"},
        )
        self.assertIn((LOS["050046"], SKOS.related, LOS["050009"]), self.graph)
        self.assertEqual(self.suggestions("050009"), set())  # Bosted og flytting

    def test_selected_children_do_not_extend_the_rule_to_their_children(self):
        graph = Graph()
        parent, first, second, grandchild = (LOS[code] for code in ("01", "02", "03", "04"))
        concepts = {parent, first, second, grandchild}
        graph.add((parent, SKOS.broadMatch, EU.GOVE))
        graph.add((first, SKOS.broader, parent))
        graph.add((second, SKOS.broader, parent))
        graph.add((grandchild, SKOS.broader, second))
        result = data_theme_csv(graph, concepts, {parent: {first, second}}, str(LOS))
        self.assertEqual([row["los_id"] for row in csv.DictReader(StringIO(result))], ["01", "02", "03"])
        for invalid in (grandchild, LOS["05"]):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "direkte undertema"):
                data_theme_csv(graph, concepts, {parent: {invalid}}, str(LOS))

    def test_child_welfare_suggestions(self):
        parent = LOS["030017"]
        descendants = set(self.graph.transitive_subjects(SKOS.broader, parent)) - {parent}
        self.assertIn(LOS["030037"], descendants)  # Barnevernsinstitusjon
        for topic in descendants:
            code = str(topic).removeprefix(str(LOS))
            with self.subTest(code=code):
                self.assertEqual(self.suggestions(code), {(str(EU.SOCI), "030017")})
                self.assertNotIn((topic, SKOS.broadMatch, EU.SOCI), self.graph)

    def test_education_support_takes_precedence_over_social_benefits(self):
        benefits = set(self.graph.transitive_subjects(SKOS.broader, LOS["120002"]))
        education = set(self.graph.transitive_subjects(SKOS.broader, LOS["120015"]))
        self.assertTrue({LOS["120040"], LOS["120041"]} <= education <= benefits)
        self.assertIn(LOS["120032"], benefits - education)  # Arbeidsavklaringspenger
        expected = []
        for topic in benefits:
            code = str(topic).removeprefix(str(LOS))
            theme, source = (EU.EDUC, "120015") if topic in education else (EU.SOCI, "120002")
            expected.append((code, str(theme), source))
            if code != source:
                self.assertFalse(list(self.graph.objects(topic, SKOS.broadMatch)), code)
        actual = [
            (r["los_id"], r["data_theme_uri"], r["kilde_los_id"])
            for r in self.rows if LOS[r["los_id"]] in benefits
        ]
        self.assertCountEqual(actual, expected)

    def test_pension_and_supplementary_benefits_share_a_source_across_branches(self):
        for code, parent in (
            ("120060", "120014"),  # Avtalefestet pensjon
            ("120061", "120014"),  # Supplerende stønad til eldre med kort botid
            ("120062", "120010"),  # Supplerende stønad til uføre flyktninger
        ):
            with self.subTest(code=code):
                self.assertEqual(set(self.graph.objects(LOS[code], SKOS.broader)), {LOS[parent]})
                self.assertEqual(self.suggestions(code), {(str(EU.SOCI), "120002")})

    def test_related_topics_do_not_inherit_soci_from_benefits(self):
        source = (str(EU.SOCI), "120002")
        pairs = (
            ("010008", "120046"),  # Kvalifiseringsprogram og kvalifiseringsstønad
            ("010009", "120059"),  # Tilrettelegging i arbeidslivet og svangerskapspenger
            ("010007", "120047"),  # Arbeidsmarkedstiltak og tilleggsstønader
            ("010007", "120048"),  # Arbeidsmarkedstiltak og tiltakspenger
            ("010012", "120030"),  # Arbeidsledighet og permittering ↔ Dagpenger
            ("010013", "120032"),  # Arbeidsevne og arbeidsavklaringspenger
            ("010015", "120056"),  # Yrkesskade og yrkessykdom ↔ Menerstatning
            ("040072", "120058"),  # Palliasjon og pleiepenger i livets sluttfase
            ("040077", "120055"),  # Omsorgsstønad og hjelpestønad
            ("080015", "120051"),  # Barnehageplass og kontantstøtte
            ("030038", "120052"),  # Barnebidrag og bidragsforskudd
        )
        for related, benefit in pairs:
            with self.subTest(benefit=benefit, related=related):
                self.assertIn((LOS[benefit], SKOS.related, LOS[related]), self.graph)
                self.assertIn((LOS[related], SKOS.related, LOS[benefit]), self.graph)
                self.assertEqual(self.suggestions(benefit), {source})
                self.assertNotIn(source, self.suggestions(related))

    def test_start_loan_does_not_inherit_econ_from_housing_finance(self):
        start_loan, housing_finance = LOS["120063"], LOS["090037"]
        self.assertEqual(set(self.graph.objects(start_loan, SKOS.broader)), {LOS["120005"]})
        self.assertEqual(set(self.graph.objects(housing_finance, SKOS.broader)), {LOS["090002"]})
        self.assertIn((start_loan, SKOS.related, housing_finance), self.graph)
        self.assertIn((housing_finance, SKOS.related, start_loan), self.graph)
        self.assertFalse(list(self.graph.objects(start_loan, SKOS.broadMatch)))
        self.assertEqual(self.suggestions("120063"), set())

    def test_personal_finance_has_only_direct_econ_mappings(self):
        parent = LOS["180001"]
        children = {"180002", "180003", "180004", "180005", "180006", "180007", "120018", "120019"}
        self.assertTrue(list(self.graph.objects(parent, SKOS.topConceptOf)))
        self.assertEqual(set(self.graph.objects(parent, SKOS.narrower)), {LOS[c] for c in children})
        self.assertEqual(set(self.graph.objects(LOS["180008"], SKOS.broader)), {LOS["180004"]})
        self.assertNotIn(LOS["120004"], self.graph.all_nodes())
        self.assertEqual(self.suggestions("120004"), set())

        direct = {"180001", "180002", "180003", "180005", "180006"}
        for code in children | {"180001", "180008"}:
            with self.subTest(code=code):
                matches = {EU.ECON} if code in direct else set()
                self.assertEqual(set(self.graph.objects(LOS[code], SKOS.broadMatch)), matches)
                self.assertEqual(self.suggestions(code), {(str(theme), code) for theme in matches})

    def test_enforcement_and_civil_disputes_keep_distinct_suggestion_sources(self):
        # Issues 754 and 757. A related topic never supplies the suggestion.
        for code, parent in (("020027", "020006"), ("020030", "020028")):
            with self.subTest(code=code):
                self.assertEqual(set(self.graph.objects(LOS[code], SKOS.broader)), {LOS[parent]})
                self.assertFalse(list(self.graph.objects(LOS[code], SKOS.broadMatch)))
                self.assertEqual(self.suggestions(code), set())

        self.assertIn((LOS["020029"], SKOS.related, LOS["020023"]), self.graph)
        self.assertEqual(self.suggestions("020023"), {(str(EU.GOVE), "020023")})
        self.assertIn((LOS["020031"], SKOS.related, LOS["050039"]), self.graph)
        self.assertEqual(self.suggestions("050039"), {(str(EU.JUST), "050037")})
        self.assertFalse(list(self.graph.objects(LOS["050039"], SKOS.broadMatch)))

    def test_land_register_does_not_extend_just_to_other_property_topics(self):
        register = LOS["090038"]
        self.assertEqual(set(self.graph.objects(register, SKOS.broader)), {LOS["090003"]})
        self.assertEqual(set(self.graph.objects(LOS["090039"], SKOS.broader)), {LOS["090003"]})
        for code in ("090013", "090014"):  # Land registration and cadastre
            self.assertIn((register, SKOS.related, LOS[code]), self.graph)
            self.assertIn((LOS[code], SKOS.related, register), self.graph)
        for code in ("090013", "090014", "090015", "090031", "090032", "090039"):
            with self.subTest(code=code):
                self.assertFalse(list(self.graph.objects(LOS[code], SKOS.broadMatch)))
                self.assertEqual(self.suggestions(code), set())

    def test_participation_and_patient_rights_keep_separate_sources(self):
        participation = LOS["040045"]
        self.assertEqual(set(self.graph.objects(participation, SKOS.broader)), {LOS["040001"]})
        for code in ("020002", "040008", "040046"):
            self.assertIn((participation, SKOS.related, LOS[code]), self.graph)
            self.assertIn((LOS[code], SKOS.related, participation), self.graph)

        groups = (
            ("020002", EU.GOVE, {"020007", "020008", "020009", "020010"}),
            ("040008", EU.HEAL, {
                "040046", "040047", "040048", "040049", "040050",
                "040078", "040079", "040080", "040094", "040095",
            }),
            ("040045", EU.HEAL, set()),
        )
        for source, theme, descendants in groups:
            with self.subTest(source=source):
                expected = descendants | {source}
                actual = [row["los_id"] for row in self.rows if row["kilde_los_id"] == source]
                self.assertCountEqual(actual, expected)
                for code in expected:
                    self.assertEqual(self.suggestions(code), {(str(theme), source)})
                for code in descendants:
                    self.assertFalse(list(self.graph.objects(LOS[code], SKOS.broadMatch)))

    def test_breastfeeding_under_nutrition_and_related_to_postpartum_period(self):
        nutrition, postpartum, breastfeeding = LOS["040018"], LOS["040062"], LOS["040065"]
        for topic, parent in (
            (nutrition, LOS["040002"]), (breastfeeding, nutrition), (postpartum, LOS["040011"]),
        ):
            self.assertEqual(set(self.graph.objects(topic, SKOS.broader)), {parent})
            self.assertIn((parent, SKOS.narrower, topic), self.graph)
        self.assertNotIn((postpartum, SKOS.narrower, breastfeeding), self.graph)
        for topic in (postpartum, breastfeeding):
            self.assertIn((LOS["010"], SKOS.member, topic), self.graph)
        self.assertIn((postpartum, SKOS.related, breastfeeding), self.graph)
        self.assertIn((breastfeeding, SKOS.related, postpartum), self.graph)
        # The related link to breastfeeding must not transfer HEAL to postpartum care.
        self.assertEqual(self.suggestions("040062"), set())

    def test_general_practitioner_services_hierarchy_memberships_and_links(self):
        services, gp, urgent_care = LOS["040101"], LOS["040093"], LOS["040090"]
        self.assertEqual(set(self.graph.objects(services, SKOS.broader)), {LOS["040001"]})
        self.assertIn((LOS["040001"], SKOS.narrower, services), self.graph)
        self.assertEqual(set(self.graph.objects(services, SKOS.narrower)), {gp, urgent_care})
        for topic in (gp, urgent_care):
            self.assertEqual(set(self.graph.objects(topic, SKOS.broader)), {services})
            self.assertNotIn((LOS["040001"], SKOS.narrower, topic), self.graph)
        for topic in (services, gp, urgent_care):
            self.assertIn((LOS["001"], SKOS.member, topic), self.graph)
        self.assertIn((gp, SKOS.related, urgent_care), self.graph)
        self.assertIn((urgent_care, SKOS.related, gp), self.graph)

    def test_patient_travel_hierarchy_and_links(self):
        travel = LOS["040049"]
        self.assertEqual(set(self.graph.objects(travel, SKOS.broader)), {LOS["040008"]})
        self.assertIn((LOS["005"], SKOS.member, travel), self.graph)
        self.assertEqual(set(self.graph.objects(travel, SKOS.narrower)), {LOS["040094"], LOS["040095"]})
        for code in ("040094", "040095"):
            self.assertEqual(set(self.graph.objects(LOS[code], SKOS.broader)), {travel})
        self.assertIn((LOS["040095"], SKOS.related, LOS["040080"]), self.graph)
        self.assertIn((LOS["040080"], SKOS.related, LOS["040095"]), self.graph)

    def test_patient_injury_and_safety_hierarchy_memberships_and_links(self):
        injury, safety = LOS["040099"], LOS["040100"]
        for topic in (injury, safety):
            with self.subTest(topic=topic):
                self.assertEqual(set(self.graph.objects(topic, SKOS.broader)), {LOS["040001"]})
                self.assertEqual(
                    set(self.graph.subjects(SKOS.member, topic)),
                    {LOS["001"], LOS["002"], LOS["003"]},
                )
        for related in (LOS["040008"], LOS["120056"], safety):
            self.assertIn((injury, SKOS.related, related), self.graph)
            self.assertIn((related, SKOS.related, injury), self.graph)

    def test_assistive_products_have_no_direct_or_inherited_data_theme(self):
        # Issues 763 and 764 leave the choice of EU theme to the dataset publisher.
        parent = LOS["040010"]
        children = {
            "040055", "040056", "040057", "040058", "040059", "040083",
            "040096", "040097", "040098",
        }
        self.assertEqual(set(self.graph.objects(parent, SKOS.broader)), {LOS["040001"]})
        self.assertEqual(set(self.graph.objects(parent, SKOS.narrower)), {LOS[c] for c in children})
        for code in children | {"040010"}:
            with self.subTest(code=code):
                self.assertFalse(list(self.graph.objects(LOS[code], SKOS.broadMatch)))
                self.assertEqual(self.suggestions(code), set())

    def test_municipal_fees_have_no_automatic_data_theme(self):
        for code, parent in (("070055", "070004"), ("100057", "100027")):
            with self.subTest(code=code):
                topic = LOS[code]
                self.assertEqual(set(self.graph.objects(topic, SKOS.broader)), {LOS[parent]})
                self.assertIn((LOS["001"], SKOS.member, topic), self.graph)
                self.assertFalse(list(self.graph.objects(topic, SKOS.broadMatch)))
                self.assertEqual(self.suggestions(code), set())
        # Waste collection is a sibling. Chimney sweeping is the fee's parent.
        self.assertIn((LOS["070024"], SKOS.broader, LOS["070004"]), self.graph)
        self.assertIn((LOS["070055"], SKOS.related, LOS["070024"]), self.graph)
        self.assertIn((LOS["070024"], SKOS.related, LOS["070055"]), self.graph)
        self.assertNotIn((LOS["100057"], SKOS.related, LOS["100027"]), self.graph)
        self.assertNotIn((LOS["100027"], SKOS.related, LOS["100057"]), self.graph)

    def test_occupational_injury_has_no_fixed_data_theme(self):
        self.assertIn((LOS["010015"], SKOS.broader, LOS["010001"]), self.graph)
        self.assertEqual(set(self.graph.objects(LOS["010015"], SKOS.broadMatch)), set())
        self.assertEqual(self.suggestions("010015"), set())

    def test_retired_benefit_topics_have_no_suggestions(self):
        for code in ("120008", "120009", "120035"):  # Issues 780, 782 and 784
            with self.subTest(code=code):
                self.assertEqual(self.suggestions(code), set())

    def test_individual_plan_has_no_fixed_data_theme(self):
        self.assertIn((LOS["050036"], SKOS.broader, LOS["050001"]), self.graph)
        self.assertEqual(self.suggestions("050036"), set())

    def test_ict_accessibility_does_not_inherit_soci_from_digital_inclusion(self):
        # Issue 736 leaves the choice of EU theme for accessibility data to the publisher.
        self.assertIn((LOS["050047"], SKOS.related, LOS["160004"]), self.graph)
        self.assertEqual(self.suggestions("050047"), {(str(EU.GOVE), "050047")})
        self.assertEqual(self.suggestions("160004"), {(str(EU.SOCI), "160004")})
        self.assertEqual(set(self.graph.objects(LOS["160002"], SKOS.broader)), {LOS["160004"]})
        self.assertNotIn((LOS["160002"], SKOS.broadMatch, EU.SOCI), self.graph)
        self.assertEqual(self.suggestions("160002"), set())

    def test_information_management_has_no_fixed_data_theme(self):
        # Issue 640 leaves the choice of EU theme to the dataset publisher.
        self.assertEqual(set(self.graph.objects(LOS["160003"], SKOS.broader)), {LOS["160001"]})
        self.assertEqual(self.suggestions("160003"), set())

    def test_no_automatic_suggestion_via_samliv_or_se_ogsaa(self):
        self.assertIn((LOS["030036"], SKOS.broader, LOS["030009"]), self.graph)
        self.assertEqual(self.suggestions("030036"), set())  # Prøvingsattest for ekteskap
        self.assertIn((LOS["040064"], SKOS.related, LOS["040084"]), self.graph)
        self.assertEqual(self.suggestions("040064"), set())  # Assistert befruktning
        self.assertIn((LOS["040009"], SKOS.related, LOS["040054"]), self.graph)
        self.assertEqual(self.suggestions("040009"), set())  # Legemidler
