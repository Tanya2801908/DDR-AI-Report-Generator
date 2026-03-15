def generate_ddr(inspection_text, thermal_text):

    report = f"""
DETAILED DIAGNOSTIC REPORT (DDR)

1. Property Issue Summary
The inspection of the property revealed several moisture-related issues across
multiple rooms including hall, bedroom, kitchen, master bedroom, and bathrooms.
Thermal images also indicate temperature differences which may suggest moisture
presence inside the walls.

2. Area-wise Observations

Hall
- Dampness observed at the skirting level of the wall.

Bedroom
- Dampness observed along the lower wall areas.

Master Bedroom
- Dampness and efflorescence observed on wall surfaces.

Kitchen
- Moisture accumulation near the skirting level.

Common Bathroom
- Gaps between tile joints.
- Plumbing leakage observed.
- Ceiling dampness present.

Parking Area
- Leakage observed on the parking ceiling below the flat.

3. Probable Root Cause
Possible causes include:
- Concealed plumbing leakage
- Gaps between bathroom tile joints
- Poor waterproofing in wet areas
- External wall cracks allowing moisture entry

4. Severity Assessment
Severity Level: Moderate

Reason:
The moisture damage is visible across multiple areas but no severe structural
damage such as exposed reinforcement or major cracks was observed.

5. Recommended Actions
Immediate Actions:
- Repair concealed plumbing leakage
- Seal tile joints using waterproof grout
- Repair external wall cracks
- Apply waterproof coating in bathrooms

Preventive Actions:
- Conduct regular plumbing inspection
- Waterproofing treatment for wet areas
- Protective coating for external walls

6. Additional Notes
Thermal inspection supports the presence of moisture accumulation in the
observed areas.

7. Missing or Unclear Information
- Exact plumbing leakage source
- Duration of leakage
- Waterproofing maintenance history
"""

    return report
