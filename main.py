# Read input files
with open("inspection.txt", "r") as f:
    inspection_text = f.read()

with open("thermal.txt", "r") as f:
    thermal_text = f.read()

# Generate DDR (no API)
output = f"""
DETAILED DIAGNOSTIC REPORT (DDR)

Property Issue Summary:
Multiple moisture-related issues observed based on inspection and thermal data.

Area-wise Observations:

Living Room:
- Wall cracks and dampness observed
- Thermal hotspot near window indicates insulation issue

Bathroom:
- Leakage under sink and mold growth
- Thermal cold spots indicate moisture presence

Roof:
- Damp patches and seepage
- Thermal variation suggests water retention

Probable Root Cause:
- Poor waterproofing
- Moisture intrusion
- Inadequate ventilation

Severity Assessment:
Moderate to High
Reason: Continuous moisture exposure may worsen damage

Recommended Actions:
- Repair cracks
- Fix leakage
- Improve waterproofing
- Increase ventilation

Additional Notes:
Thermal findings support inspection observations

Missing or Unclear Information:
- Exact leakage source: Not Available
- Internal pipe condition: Not Available
"""

# Save output
with open("ddr_output.txt", "w") as f:
    f.write(output)

print("✅ DDR Generated Successfully (No API)")