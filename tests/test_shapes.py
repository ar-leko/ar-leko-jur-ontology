"""Pruebas de las formas SHACL de datos de AR-LEKO-JUR.

El grafo de datos incluye la ontología para que la lista de delitos y los
esquemas estén visibles. pySHACL se ejecuta sin inferencia OWL.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES_PATH = ROOT / "shapes" / "arlekojur-shapes.ttl"
ONTO_PATH = ROOT / "ontology" / "arlekojur-1.0.1.ttl"
VALID_PATH = ROOT / "tests" / "data" / "valido.ttl"

SHAPES = Graph().parse(SHAPES_PATH, format="turtle")
ONTOLOGY = Graph().parse(ONTO_PATH, format="turtle")


def run(turtle: str | None = None, *, include_ontology: bool = True):
    data = Graph()
    if include_ontology:
        data += ONTOLOGY
    if turtle:
        data.parse(data=turtle, format="turtle")
    elif not include_ontology:
        raise ValueError("no hay grafo de datos")
    conforms, report_graph, report_text = validate(
        data,
        shacl_graph=SHAPES,
        inference="none",
        abort_on_first=False,
        allow_warnings=True,
    )
    return conforms, report_graph, report_text


def load(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ShapesTests(unittest.TestCase):
    def assertViolation(self, turtle: str, message: str):
        conforms, _, text = run(turtle)
        self.assertFalse(conforms, text)
        self.assertIn(message, text)

    def assertConforms(self, turtle: str | None = None, *, include_ontology: bool = True):
        conforms, _, text = run(turtle, include_ontology=include_ontology)
        self.assertTrue(conforms, text)

    def test_ontologia_sin_instancias_conforme(self):
        self.assertConforms()

    def test_ejemplo_valido_conforme(self):
        self.assertConforms(load(VALID_PATH))

    def test_caso_sin_identificador_local(self):
        self.assertViolation(
            """
            @prefix arlekojur: <https://w3id.org/arleko-jur#> .
            @prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
            @prefix ex: <https://example.org/arleko-jur-test#> .
            ex:unidad a arlekojur:UnidadOperativa ;
                arlekojur:fuero ajv:Fuero-Penal .
            ex:caso a arlekojur:Caso ;
                arlekojur:tramitadoPor ex:unidad .
            """,
            "El caso lleva su identificador local.",
        )

    def test_codigo_en_la_imputacion(self):
        self.assertViolation(
            """
            @prefix arlekojur: <https://w3id.org/arleko-jur#> .
            @prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
            @prefix ex: <https://example.org/arleko-jur-test#> .
            ex:caso a arlekojur:Caso ;
                arlekojur:identificadorLocal "IPP-100" ;
                arlekojur:tramitadoPor ex:unidad .
            ex:unidad a arlekojur:UnidadOperativa ;
                arlekojur:fuero ajv:Fuero-Penal .
            ex:imputacion a arlekojur:ImputacionDelito ;
                arlekojur:registradaEn ex:caso ;
                arlekojur:delito ajv:Delito-CP.079.0.00.00.00 ;
                arlekojur:codigoDelito "CP.079.0.00.00.00" .
            """,
            "El código no se escribe en el expediente.",
        )

    def test_delito_repetido(self):
        self.assertViolation(
            """
            @prefix arlekojur: <https://w3id.org/arleko-jur#> .
            @prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
            @prefix ex: <https://example.org/arleko-jur-test#> .
            ex:unidad a arlekojur:UnidadOperativa ;
                arlekojur:fuero ajv:Fuero-Penal .
            ex:caso a arlekojur:Caso ;
                arlekojur:identificadorLocal "IPP-100" ;
                arlekojur:tramitadoPor ex:unidad .
            ex:una a arlekojur:ImputacionDelito ;
                arlekojur:registradaEn ex:caso ;
                arlekojur:delito ajv:Delito-CP.079.0.00.00.00 .
            ex:otra a arlekojur:ImputacionDelito ;
                arlekojur:registradaEn ex:caso ;
                arlekojur:delito ajv:Delito-CP.079.0.00.00.00 .
            """,
            "Ese delito ya está imputado en el mismo expediente.",
        )

    def test_edad_con_tramo_65(self):
        self.assertViolation(
            """
            @prefix arlekojur: <https://w3id.org/arleko-jur#> .
            @prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
            @prefix ex: <https://example.org/arleko-jur-test#> .
            ex:persona a arlekojur:PersonaDenunciada ;
                arlekojur:vinculadaA ex:caso ;
                arlekojur:edadAnios 70 ;
                arlekojur:tramoEdad ajv:TramoEdad-65oMas .
            ex:caso a arlekojur:Caso ;
                arlekojur:identificadorLocal "IPP-100" ;
                arlekojur:tramitadoPor ex:unidad .
            ex:unidad a arlekojur:UnidadOperativa ;
                arlekojur:fuero ajv:Fuero-Penal .
            """,
            "Si se usa el tramo de 65 años o más, no se informa la edad en años.",
        )

    def test_tramo_solo_es_valido(self):
        self.assertConforms(
            """
            @prefix arlekojur: <https://w3id.org/arleko-jur#> .
            @prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
            @prefix ex: <https://example.org/arleko-jur-test#> .
            ex:persona a arlekojur:PersonaDenunciada ;
                arlekojur:vinculadaA ex:caso ;
                arlekojur:tramoEdad ajv:TramoEdad-65oMas .
            ex:caso a arlekojur:Caso ;
                arlekojur:identificadorLocal "IPP-100" ;
                arlekojur:tramitadoPor ex:unidad .
            ex:unidad a arlekojur:UnidadOperativa ;
                arlekojur:fuero ajv:Fuero-Penal .
            """
        )


if __name__ == "__main__":
    unittest.main()
