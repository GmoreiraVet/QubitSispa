# concentration_to_volume_multiple.py

def calculate_values(concentration_ng_per_ml, volume_ul=20):
    # Convert µL to mL
    volume_ml = volume_ul / 1000

    # Calculate nanograms in the given volume
    ng_in_sample = concentration_ng_per_ml * volume_ml

    # Convert nanograms to micrograms
    ug_in_sample = ng_in_sample / 1000

    # Multiply by 0.5
    multiplied_by_half = ug_in_sample * 0.5

    # Multiply by 100 → final volume in µL
    final_ul = multiplied_by_half * 100

    # Print results
    print(f"\nConcentration: {concentration_ng_per_ml} ng/mL")
    print(f"Volume used: {volume_ul} µL ({volume_ml:.4f} mL)")
    print(f"Nanograms in sample: {ng_in_sample:.4f} ng")
    print(f"Micrograms in sample: {ug_in_sample:.4f} µg")
    print(f"After multiplying by 0.5: {multiplied_by_half:.4f} µg")
    print(f"After multiplying by 100 → Final volume: {final_ul:.4f} µL")

    return final_ul
# Gaming bro

if __name__ == "__main__":
    input_values = input("Enter concentrations (ng/mL) separated by commas: ")
    concentrations = [float(x.strip()) for x in input_values.split(",")]

    volume_ul = float(input("Enter volume used in µL (default 20): ") or 20)

    for conc in concentrations:
        calculate_values(conc, volume_ul)
