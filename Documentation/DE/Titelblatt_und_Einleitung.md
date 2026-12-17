# Dokumentation der OCP-Ontologie: Ontology for Chronological Processes

## Titelblatt
- **Titel**: Dokumentation der OCP-Ontologie: Ontology for Chronological Processes
- **Autor**: Albrecht Vaatz
- **Version**: 1.0 (Stand: Veröffentlichungspaket)
- **Datum**: 2026-12-01
- **Lizenz**: CC-BY-4.0 (siehe [LICENSE](../../LICENSE))
- **Quellen**: `TBOX/OCP_TBOX.ttl`, `SHACL/OCP_SHACL-Shapes.ttl`, `SPARQL/construct/` (8 CONSTRUCT-Dateien, 14 Nachweis-Fälle, CMA-Pipeline 9 Schritte, `05` doppelt), `ABOX/construct_verification/`, `ABOX/failcases/`
- **Aufbau**: Abschnitte 1–7, Anhänge, CQs, NACHWEIS_CONSTRUCT

## Einleitung

### Überblick
Die Ontology for Chronological Processes (OCP) stellt eine gezielte Erweiterung der OWL-Time-Ontology dar (Cox & Little, 2022), die speziell darauf ausgelegt ist, chronologische Prozesse in einer flexiblen und domänenunabhängigen Weise zu modellieren. Im Kern ermöglicht OCP die strukturierte Darstellung von Zeitabläufen, die unvollständig, iterativ oder andauernd sein können, ohne an spezifische Branchen wie die Bauindustrie gebunden zu sein. Durch die Erweiterung grundlegender Konzepte aus OWL-Time – wie `time:Instant` für präzise Zeitpunkte und `time:Interval` für Zeitspannen – integriert OCP dedizierte Klassen und Properties, die komplexe Prozesse abbilden. Dies umfasst die Handhabung von Phasen, iterativen Zyklen und Übergängen, was OCP zu einem vielseitigen Werkzeug für Anwendungen in Bereichen wie Projektmanagement, Logistik oder allgemeiner Prozessmodellierung macht.

Der primäre Zweck von OCP besteht darin, Lücken in der OWL-Time-Ontology zu schließen, die sich auf allgemeine Zeitkonzepte beschränkt und keine spezifischen Strukturen für iterative oder unfertige Prozesse bietet. Mit Klassen wie `ocp:Process`, `ocp:Phase`, `ocp:Cycle` und `ocp:Transition` sowie Properties wie `ocp:hasActualBeginning` oder `ocp:belongsToProcess` schafft OCP eine präzise, skalierbare Grundlage für chronologische Modelle. Die Ontologie ist so konzipiert, dass sie unabhängig von branchenspezifischen Anforderungen eingesetzt werden kann und als Basis für weitere Erweiterungen dient. Sie adressiert reale Herausforderungen in der Prozessmodellierung, wie sie in der Literatur hervorgehoben werden (z. B. Vaatz et al., 2023): Die klare Unterscheidung zwischen tatsächlichen und geschätzten Zeitpunkten, die Unterstützung iterativer Strukturen und die Gewährleistung logischer Konsistenz durch Validierungsmechanismen. Dadurch eignet sich OCP nicht nur als reine Erweiterung von OWL-Time, sondern auch für Szenarien, in denen zeitliche Sequenzen, Wiederholungen und flexible Enden eine zentrale Rolle spielen, etwa in der Simulation von Workflows oder der Analyse von Event-Ketten.

OCP betont die Allgemeingültigkeit und Modularität, um eine breite Anwendbarkeit zu gewährleisten. Sie kann in RDF-basierten Systemen integriert werden und unterstützt die Erstellung komplexer Modelle, die über einfache Zeitlinien hinausgehen. In dieser Dokumentation werden die Elemente detailliert erläutert, mit Fokus auf ihre Erweiterung von OWL-Time und der zugrunde liegenden Logik für die Konstruktion selbst hochkomplexer Prozesse.

### Metadaten der Ontologie
- **Ontologie-IRI**: `https://w3id.org/cmod/ocp` (Term-Namespace: `https://w3id.org/cmod/ocp#`)
- **Prefix**: `ocp: <https://w3id.org/cmod/ocp#>`
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`)
- **Kommentar** (aus der aktuellen TBox): "Ontology for Chronological Processes (OCP) is an extension of the OWL-Time ontology, designed to better describe unfinished, iterative, and ongoing processes."
- **Version und Umfang**: Die Ontologie umfasst derzeit 6 Kernklassen (u. a. `ocp:Cycle`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`), 29 Object Properties und 4 Datatype Properties (Stand: aktuelle TBox-Version in `OCP_TBOX.ttl`). Sie ist modular aufgebaut und verwendet SHACL-Shapes aus `OCP_SHACL-Shapes.ttl` für die Validierung.
- **Lizenz**: CC-BY-4.0 (siehe [LICENSE](../../LICENSE)).

Diese Ontologie verwendet SHACL-Shapes (aus `OCP_SHACL-Shapes.ttl`) zur Validierung, um die korrekte Anwendung der Elemente zu gewährleisten. Neben den zeitlichen Kernkonzepten bietet OCP ein Lifecycle-Modul (`ocp:Lifecycle`, `ocp:hasLifecycle`, `ocp:lifecycleOf`) sowie ein reifiziertes Parthood-Modul (`ocp:ParthoodAssertion`, `ocp:member`, `ocp:whole`, `ocp:validDuring`), mit denen zeitlich qualifizierte Teil-Ganzes-Beziehungen modelliert und über die Lebensdauer von Entitäten hinweg geprüft werden können.

### Aufbau der Dokumentation
1. Überblick
2. Klassen
3. Object Properties
4. Datatype Properties
5. SHACL-Shapes
6. Anwendungsbeispiele und Best Practices
7. Rolle im cMod-Ökosystem
8. Anhänge (inkl. Glossar, ABOX-Serienübersicht, Referenzen, Index)
9. CQs (Competency Questions)
10. NACHWEIS_CONSTRUCT (Nachweisführung der CONSTRUCT-Queries)
