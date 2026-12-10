"""Build optional EU Data Theme suggestions from the Los hierarchy."""

import csv
from io import StringIO

from rdflib.namespace import DCTERMS, SKOS


INHERIT_COLUMN = "Foreslå datatema for undertemaer"
DATA_THEME = "http://publications.europa.eu/resource/authority/data-theme/"


def data_theme_csv(graph, concepts, inheritable, los_namespace):
    direct = {
        concept: sorted(
            target for target in graph.objects(concept, SKOS.broadMatch)
            if str(target).startswith(DATA_THEME)
        )
        for concept in concepts
    }
    for concept in inheritable:
        if not direct.get(concept):
            raise ValueError(f"Arv av datatemaforslag krever en direkte EU-kobling på {concept}")

    # RC1 uses the stable local code in the Los URI.
    identifiers = {}
    for concept in concepts:
        identifier = graph.value(concept, DCTERMS.identifier, any=False)
        if identifier is None:
            if not str(concept).startswith(los_namespace):
                raise ValueError(f"Mangler lokal ID for {concept}")
            identifier = str(concept)[len(los_namespace):]
        identifiers[concept] = str(identifier)
    if len(set(identifiers.values())) != len(concepts) or "" in identifiers.values():
        raise ValueError("Oppslagstabellen krever en unik lokal ID for hvert Los-tema")

    output = StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("los_id", "data_theme_uri", "kilde_los_id"))
    for concept in sorted(concepts, key=identifiers.__getitem__):
        source = concept
        visited = set()
        while source is not None:
            if source in visited:
                raise ValueError(f"Syklus i Los-hierarkiet ved {source}")
            visited.add(source)
            if direct[source] and (source == concept or source in inheritable):
                for target in direct[source]:
                    writer.writerow((identifiers[concept], str(target), identifiers[source]))
                break
            source = graph.value(source, SKOS.broader, any=False)
    return output.getvalue()
