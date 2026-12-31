# Protecting a living landscape
**Project SECURE | AlUla, Saudi Arabia | Public-source heritage visualization**

![Protecting a living landscape](project_secure_heritage_context.png)

## How to interpret the map and graphic

The map is a schematic of four publicly promoted cultural destinations in AlUla's heritage corridor, in general north-to-south order. Its abstract landscape lines are decorative, not elevation contours; distances and point locations are not measured. These landmarks put the broader heritage setting of the project into context. The map does **not** identify them as SECURE participants. The source documents reviewed do not establish a public visitor-facing site membership inventory for the SECURE programme.

The dot chart is a separate, quantitative representation of the actual reported programme: 39 heritage assets, including 22 priority assets in Phase 1 and 17 in Phase 2. Every dot represents one reported asset; dots do not indicate geographic position, asset category, protection status or completion. The project covered multiple heritage asset types, including railway stations, Ottoman-period castles and forts, rock art, tombs and settlements.

Fallon Akerson participated as an archaeological monitor during the protective works in 2024. This independently composed portfolio visualization uses public sources, not her original field records; the total represents project-wide reported scope, not her individual monitoring count. Accurate site-by-site mapping would require an authorized and suitable public inventory, which is not established here.

## Data and sources

| Element | Supporting source |
|---|---|
| 39 total, 22 Phase 1, 17 Phase 2 | Chronicle Heritage case study PDF, p. 1 |
| Heritage asset classes | Chronicle Heritage case study PDF, p. 1 |
| Programme context in 2024 | Royal Commission for AlUla, IAIA24 slides 14 and 24; the latter gives an initial planning count, which is not treated as the reported final phase count |
| Four contextual visitor landmarks, north–south ordering | RCU Journey Through Time Masterplan, section “What are the key elements of the Journey Through Time Masterplan?” |

1. [Chronicle Heritage, Project SECURE Heritage Impact Assessment (2024)](https://www.chronicleheritage.com/wp-content/uploads/2024/04/Chronicle_Case-Study_Project-Secure-HIA_v3.pdf).
2. [Rakan Alanazi, RCU, The role of Impact Assessments in protecting and enhancing heritage (IAIA24, 2024)](https://2024.iaia.org/presentations/Rakan%20IAIA24.%20Final.pdf).
3. [Royal Commission for AlUla, Journey Through Time Masterplan](https://www.rcu.gov.sa/en/strategic-initiatives/journey-through-time-masterplan).
4. [Experience AlUla, visitor centres](https://www.experiencealula.com/en/plan-your-trip/alula-visitor-centres).

No site-level coordinates, access routes, fencing alignments or security plans are reproduced. The schematic is original and does not reproduce the cited sources' maps. 

## Reproduce locally

```bash
python -m pip install -r requirements.txt
python plot.py
```

Exports a 3000 × 2000 PNG and an editable vector SVG without network access or API keys.
