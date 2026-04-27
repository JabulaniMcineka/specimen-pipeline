import pandas as pd
from datetime import date, datetime

"""
Specimen Shipment Pipeline
==========================
Replicates the KNIME pipeline in plain Python.

Steps:
  1. Load sample data (REDCap info, specimen IDs, LIMS sample log, previous shipments)
  2. Merge & enrich (join patient info onto specimens)
  3. Assign sample type (EDT1 / EDTA / EDT2)
  4. Generate new shipment number
  5. Validate specimens — flag errors, drop LIMS duplicates
  6. Save outputs:
       - shipping_log.xlsx   → valid specimens ready to ship
       - error_log.xlsx      → rows that failed validation
       - summary.xlsx        → counts & overview

#HOW TO USE WITH YOUR OWN FILES:
  - Replace the "--- SAMPLE DATA ---" section with pd.read_excel() calls
  - Update column names to match your actual files (marked with # <-- UPDATE)
"""

# =============================================================================
# SECTION 1 — SAMPLE DATA
# Replace each block below with:  df = pd.read_excel("your_file.xlsx")
# =============================================================================


def load_data():
    """
    Returns four DataFrames that mirror the four KNIME inputs.
    Swap these out for pd.read_csv() when you have real files.
    """
    # --- REDCap Info: one row per field per patient event ---
    redcap_info = pd.read_csv(r"C:\Users\Jabulani.Mcineka\Downloads\python Piipeline still need to put in repo\Data\redcap_info.csv")

    # --- REDCap Specimen IDs: one row per specimen ---
    redcap_specimens = pd.read_csv(r"C:\Users\Jabulani.Mcineka\Downloads\python Piipeline still need to put in repo\Data\redcap_specimens.csv")
    
    # --- LIMS Sample Log: specimens already registered in the lab system ---
    lims_sample_log = pd.read_csv(r"C:\Users\Jabulani.Mcineka\Downloads\python Piipeline still need to put in repo\Data\lims_sample_log.csv")
    
    # --- LIMS Previous Shipments: used to generate the next shipment number ---
    lims_prev_shipments  = pd.read_csv(r"C:\Users\Jabulani.Mcineka\Downloads\python Piipeline still need to put in repo\Data\lims_prev_shipments.csv")
    
    
    return redcap_info,redcap_specimens, lims_sample_log, lims_prev_shipments


# =============================================================================
# SECTION 2 — MERGE & ENRICH
# Pivot REDCap info from long format (one row per field) to wide (one row per patient)
# then join onto specimens
# =============================================================================

def merge_and_enrich(redcap_info, redcap_specimens):
    """
    Converts the long-format REDCap info table into one row per patient/event,
    then merges it onto the specimen table.
    """

    # Pivot: each field_name becomes its own column
    # e.g. rows [record=P001, field_name=dob, value=1990] → column dob on P001's row
    info_wide = redcap_info.pivot_table(
        index=["project_id", "record", "event"],   # <-- UPDATE if your key columns differ
        columns="field_name",                       # <-- UPDATE
        values="value",
        aggfunc="first"
    ).reset_index()

    # Flatten column names after pivot
    info_wide.columns.name = None

    # Join patient info onto specimens using project_id + record + event
    merged = redcap_specimens.merge(
        info_wide,
        on=["project_id", "record", "event"],      # <-- UPDATE join keys if needed
        how="left"
    )

    # Map gender codes to readable labels
    gender_map = {"M": "Male", "F": "Female", "O": "Other"}
    merged["gender"] = merged["sex"].map(gender_map).fillna("Unknown")  # <-- UPDATE "sex" if needed

    return merged






# =============================================================================
# SECTION 3 — ASSIGN SAMPLE TYPE LABELS
# Maps the short code to a human-readable label
# =============================================================================




# =============================================================================
# SECTION 4 — GENERATE SHIPMENT NUMBER
# Finds the highest existing shipment number and increments it by 1
# =============================================================================









# =============================================================================
# SECTION 5 — VALIDATE SPECIMENS
# Checks for missing/invalid fields, removes LIMS duplicates, logs all errors
# =============================================================================






# ------------------------------------------------------------------
# CHECK 1: Drop specimens already in LIMS (deduplication)
# ------------------------------------------------------------------











# ------------------------------------------------------------------
# CHECK 2: Missing QR code
# ------------------------------------------------------------------






# ------------------------------------------------------------------
# CHECK 3: Missing collection date
# ------------------------------------------------------------------





# ------------------------------------------------------------------
# CHECK 4: Missing collected_by
# ------------------------------------------------------------------





# ------------------------------------------------------------------
# CHECK 5: Specimen ID length — must be exactly 6 characters
# (adjust the number below to match your lab's ID format)
# ------------------------------------------------------------------





# ------------------------------------------------------------------
# Build final valid and error DataFrames
# ------------------------------------------------------------------









# =============================================================================
# SECTION 6 — STYLE & SAVE EXCEL FILES
# Applies consistent formatting and saves each output workbook
# =============================================================================







# =============================================================================
# SECTION 7 — MAIN: runs all steps in order
# =============================================================================

if __name__ == "__main__":
    # Step 1: Load
    redcap_info, redcap_specimens, lims_sample_log, lims_prev_shipments = load_data()

    # Step 2: Merge
    merged = merge_and_enrich(redcap_info, redcap_specimens)


    print(merged)
    # (Next steps will plug in here)
    # merged = assign_sample_type(merged)
    # shipment_no = generate_shipment(lims_prev_shipments)
    # valid, errors = validate(merged, lims_sample_log)

    print("Pipeline ran successfully")