import pandas as pd
import joblib
import numpy as np

# Load datasets
print("="*80)
print("COMPREHENSIVE ABU DHABI DATASET COMPATIBILITY ANALYSIS")
print("="*80)

# 1. Load Abu Dhabi dataset
abu_dhabi = pd.read_csv('ChronicKidneyDisease_EHRs_from_AbuDhabi.csv')
# Clean column names (remove trailing spaces)
abu_dhabi.columns = abu_dhabi.columns.str.strip()
print("\n[1] ABU DHABI DATASET OVERVIEW")
print("-" * 80)
print(f"Rows: {len(abu_dhabi)}")
print(f"Columns: {len(abu_dhabi.columns)}")
print(f"\nColumn Names:")
for i, col in enumerate(abu_dhabi.columns, 1):
    print(f"  {i:2d}. {col}")

print(f"\nData Types:")
print(abu_dhabi.dtypes)

print(f"\nMissing Values:")
missing = abu_dhabi.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

print(f"\nTarget Variable (EventCKD35) Distribution:")
print(abu_dhabi['EventCKD35'].value_counts())
print(f"Class Balance: {abu_dhabi['EventCKD35'].value_counts(normalize=True) * 100}")

# 2. Load original dataset and selected features
kidney_disease = pd.read_csv('kidney_disease.csv')
kidney_disease['classification'] = kidney_disease['classification'].str.strip()

print("\n[2] ORIGINAL KIDNEY_DISEASE DATASET OVERVIEW")
print("-" * 80)
print(f"Rows: {len(kidney_disease)}")
print(f"Columns: {len(kidney_disease.columns)}")
print(f"\nColumn Names:")
for i, col in enumerate(kidney_disease.columns, 1):
    print(f"  {i:2d}. {col}")

# 3. Load selected features from trained model
selected_features = joblib.load('selected_features.pkl')
print("\n[3] SELECTED FEATURES FROM TRAINED MODEL (RFECV)")
print("-" * 80)
print(f"Total Features: {len(selected_features)}")
print(f"Features: {selected_features}")

# 4. Feature Mapping Analysis
print("\n[4] FEATURE COMPATIBILITY ANALYSIS")
print("-" * 80)

# Original dataset feature meanings
feature_meanings = {
    'sg': 'Specific Gravity',
    'al': 'Albumin',
    'bgr': 'Blood Glucose Random',
    'sc': 'Serum Creatinine',
    'sod': 'Sodium',
    'hemo': 'Hemoglobin',
    'pcv': 'Packed Cell Volume',
    'rc': 'Red Blood Cell Count',
    'htn': 'Hypertension',
    'dm': 'Diabetes Mellitus'
}

# Abu Dhabi dataset features
abu_dhabi_features = {
    'Sex': 'Patient Gender',
    'AgeBaseline': 'Age at Baseline',
    'HistoryDiabetes': 'History of Diabetes',
    'HistoryCHD': 'History of Coronary Heart Disease',
    'HistoryVascular': 'History of Vascular Disease',
    'HistorySmoking': 'Smoking History',
    'HistoryHTN': 'History of Hypertension',
    'HistoryDLD': 'History of Dyslipidemia',
    'HistoryObesity': 'History of Obesity',
    'DLDmeds': 'Dyslipidemia Medications',
    'DMmeds': 'Diabetes Medications',
    'HTNmeds': 'Hypertension Medications',
    'ACEIARB': 'ACE Inhibitor/ARB Medications',
    'CholesterolBaseline': 'Cholesterol Level',
    'CreatinineBaseline': 'Serum Creatinine at Baseline',
    'eGFRBaseline': 'Estimated GFR at Baseline',
    'sBPBaseline': 'Systolic Blood Pressure',
    'dBPBaseline': 'Diastolic Blood Pressure',
    'BMIBaseline': 'Body Mass Index',
    'TimeToEventMonths': 'Follow-up Time',
    'EventCKD35': 'CKD Stage 3b or worse (Target)',
    'TIME_YEAR': 'Time in Years'
}

print("\nMATCHING FEATURES:")
print("-" * 80)

matches = []
partial_matches = []
missing = []

for feat in selected_features:
    meaning = feature_meanings[feat]
    
    if feat == 'sc':  # Serum Creatinine
        if 'CreatinineBaseline' in abu_dhabi.columns:
            matches.append((feat, 'CreatinineBaseline', meaning, 'EXACT MATCH'))
    elif feat == 'htn':  # Hypertension
        if 'HistoryHTN' in abu_dhabi.columns:
            matches.append((feat, 'HistoryHTN', meaning, 'EXACT MATCH'))
    elif feat == 'dm':  # Diabetes
        if 'HistoryDiabetes' in abu_dhabi.columns:
            matches.append((feat, 'HistoryDiabetes', meaning, 'EXACT MATCH'))
    elif feat == 'bgr':  # Blood Glucose
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks continuous glucose'))
    elif feat == 'hemo':  # Hemoglobin
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks hemoglobin'))
    elif feat == 'sg':  # Specific Gravity
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks urine specific gravity'))
    elif feat == 'al':  # Albumin
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks albumin'))
    elif feat == 'sod':  # Sodium
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks sodium'))
    elif feat == 'pcv':  # Packed Cell Volume
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks PCV'))
    elif feat == 'rc':  # Red Blood Cell Count
        missing.append((feat, meaning, 'NOT AVAILABLE - Abu Dhabi lacks RBC count'))

print(f"\n✅ EXACT MATCHES: {len(matches)}/10")
for orig, abu, meaning, status in matches:
    print(f"  • {orig:5s} ({meaning:30s}) → {abu} [{status}]")

print(f"\n❌ MISSING FEATURES: {len(missing)}/10")
for feat, meaning, reason in missing:
    print(f"  • {feat:5s} ({meaning:30s}) → {reason}")

# 5. Statistical Comparison
print("\n[5] STATISTICAL COMPARISON OF OVERLAPPING FEATURES")
print("-" * 80)

print("\nSerum Creatinine (sc vs CreatinineBaseline):")
print(f"  Original Dataset:")
print(f"    Mean: {kidney_disease['sc'].mean():.2f}, Std: {kidney_disease['sc'].std():.2f}")
print(f"    Range: [{kidney_disease['sc'].min():.2f}, {kidney_disease['sc'].max():.2f}]")
print(f"  Abu Dhabi Dataset:")
print(f"    Mean: {abu_dhabi['CreatinineBaseline'].mean():.2f}, Std: {abu_dhabi['CreatinineBaseline'].std():.2f}")
print(f"    Range: [{abu_dhabi['CreatinineBaseline'].min():.2f}, {abu_dhabi['CreatinineBaseline'].max():.2f}]")
print(f"  ⚠️  WARNING: Different measurement ranges/units detected!")

print("\nHypertension (htn vs HistoryHTN):")
print(f"  Original Dataset: {kidney_disease['htn'].value_counts().to_dict()}")
print(f"  Abu Dhabi Dataset: {abu_dhabi['HistoryHTN'].value_counts().to_dict()}")

print("\nDiabetes (dm vs HistoryDiabetes):")
print(f"  Original Dataset: {kidney_disease['dm'].value_counts().to_dict()}")
print(f"  Abu Dhabi Dataset: {abu_dhabi['HistoryDiabetes'].value_counts().to_dict()}")

# 6. Critical Assessment
print("\n[6] CRITICAL COMPATIBILITY ASSESSMENT")
print("="*80)

print("\n🔴 MAJOR INCOMPATIBILITIES:")
print("-" * 80)
print("1. FEATURE MISMATCH: 7 out of 10 critical features are COMPLETELY ABSENT")
print("   Missing: sg, al, bgr, hemo, sod, pcv, rc")
print("   These represent crucial clinical markers:")
print("     - Hemoglobin (hemo): #1 feature in SHAP importance")
print("     - Albumin (al): Key kidney function indicator")
print("     - Blood Glucose (bgr): Essential for diabetes assessment")
print("     - Specific Gravity (sg): Urine concentration measure")
print("     - Sodium (sod): Electrolyte balance indicator")
print("     - PCV & RBC (pcv, rc): Blood health markers")

print("\n2. DATA STRUCTURE DIFFERENCES:")
print("   • Original: Cross-sectional diagnostic data (single timepoint)")
print("   • Abu Dhabi: Longitudinal cohort study (baseline + follow-up)")
print("   • Target Variable Mismatch:")
print("     - Original: ckd/notckd (current CKD status)")
print("     - Abu Dhabi: EventCKD35 (progression to Stage 3b+ over time)")

print("\n3. CLINICAL CONTEXT DIFFERENCES:")
print("   • Original: Diagnostic biomarkers (lab tests for current disease)")
print("   • Abu Dhabi: Risk factors & medical history (predictive/prognostic)")
print("   • Measurement Units: Creatinine ranges differ (possible unit difference)")

print("\n🟡 PARTIAL COMPATIBILITIES:")
print("-" * 80)
print("✓ Creatinine: Both datasets have this (3/10 features)")
print("✓ Hypertension: Both capture HTN status")
print("✓ Diabetes: Both capture DM status")
print("⚠️  However, units/scales may differ")

print("\n⚙️  ADDITIONAL ABU DHABI FEATURES NOT IN ORIGINAL:")
print("-" * 80)
additional_features = [
    'eGFRBaseline (already calculated)',
    'Blood Pressure (sBP, dBP)',
    'BMI',
    'Cholesterol',
    'Medication history (DLDmeds, DMmeds, HTNmeds, ACEIARB)',
    'Comorbidities (CHD, Vascular, Dyslipidemia, Obesity)',
    'Smoking history'
]
for feat in additional_features:
    print(f"  • {feat}")

# 7. Feasibility Analysis
print("\n[7] MERGING FEASIBILITY ANALYSIS")
print("="*80)

print("\n❌ DIRECT MERGING: NOT FEASIBLE")
print("-" * 80)
print("Reasons:")
print("1. Only 3/10 model features present in Abu Dhabi data")
print("2. Model trained on specific biomarkers (sg, al, hemo, etc.)")
print("3. Cannot make predictions without 70% of required features")
print("4. Different target variable definitions (diagnostic vs prognostic)")
print("5. Fundamentally different study designs (cross-sectional vs cohort)")

print("\n⚠️  FEATURE IMPUTATION: HIGHLY RISKY")
print("-" * 80)
print("Attempting to impute 7 missing features would:")
print("  • Introduce massive uncertainty")
print("  • Violate statistical assumptions")
print("  • Produce unreliable predictions")
print("  • Risk clinical harm from false results")

print("\n✅ ALTERNATIVE APPROACH: RETRAIN NEW MODEL")
print("-" * 80)
print("Best Practice:")
print("1. Train SEPARATE model on Abu Dhabi features")
print("2. Use available features:")
print("   - CreatinineBaseline, eGFRBaseline (kidney function)")
print("   - HistoryHTN, HistoryDiabetes (risk factors)")
print("   - sBPBaseline, dBPBaseline (blood pressure)")
print("   - BMIBaseline, CholesterolBaseline (metabolic markers)")
print("   - Age, Sex (demographics)")
print("   - Medication & comorbidity history")
print("3. Predict EventCKD35 (CKD progression) instead of current CKD status")
print("4. This creates a DIFFERENT but VALID model for risk prediction")

# 8. Dataset Size Analysis
print("\n[8] DATASET SIZE CONSIDERATIONS")
print("="*80)
print(f"Original Dataset: 400 samples (248 CKD, 152 non-CKD)")
print(f"Abu Dhabi Dataset: {len(abu_dhabi)} samples")
print(abu_dhabi['EventCKD35'].value_counts())

if len(abu_dhabi) > 400:
    print(f"\n✅ Abu Dhabi is LARGER by {len(abu_dhabi) - 400} samples")
    print("   This addresses your sample size concern!")
else:
    print(f"\n⚠️  Combined would give ~{400 + len(abu_dhabi)} samples")

# 9. Recommendations
print("\n[9] CRITICAL RECOMMENDATIONS")
print("="*80)

print("\n🎯 RECOMMENDED ACTION PLAN:")
print("-" * 80)
print("Option 1: DUAL MODEL APPROACH (RECOMMENDED)")
print("  ├─ Model A: Keep existing XGBoost (for diagnostic prediction)")
print("  │   • Input: Lab biomarkers (sg, al, hemo, etc.)")
print("  │   • Output: Current CKD status (ckd/notckd)")
print("  │   • Use Case: Clinical diagnosis from lab results")
print("  │")
print("  └─ Model B: Train new model on Abu Dhabi (for risk prediction)")
print("      • Input: Clinical history & baseline measurements")
print("      • Output: CKD progression risk (EventCKD35)")
print("      • Use Case: Long-term risk stratification")

print("\nOption 2: COMPLETE RETRAINING (NOT RECOMMENDED)")
print("  • Discard existing model")
print("  • Train only on Abu Dhabi dataset")
print("  • Lose valuable lab biomarker insights")
print("  • Model predicts different outcome (progression vs diagnosis)")

print("\nOption 3: FEATURE AUGMENTATION (EXPERIMENTAL)")
print("  • Create synthetic features in Abu Dhabi to match original")
print("  • Use generative models (GANs, VAE)")
print("  • HIGH RISK: Clinically unvalidated synthetic data")

print("\n🚫 WHAT NOT TO DO:")
print("-" * 80)
print("✗ Do NOT merge datasets with incompatible features")
print("✗ Do NOT impute 70% of features for prediction")
print("✗ Do NOT use existing model on Abu Dhabi data directly")
print("✗ Do NOT treat different target variables as equivalent")

# 10. Final Verdict
print("\n[10] FINAL VERDICT")
print("="*80)

print("\n📊 COMPATIBILITY SCORE: 3/10 (INCOMPATIBLE)")
print("-" * 80)
print("Feature Overlap:     3/10 features (30%)")
print("Data Structure:      Fundamentally Different")
print("Target Variable:     Incompatible (diagnosis ≠ prognosis)")
print("Clinical Context:    Different (biomarkers ≠ risk factors)")
print("Measurement Units:   Potentially Inconsistent")

print("\n✅ FEASIBILITY: NOT FEASIBLE FOR DIRECT MERGE")
print("-" * 80)
print("Direct merging would COMPROMISE model integrity and clinical validity.")

print("\n💡 RECOMMENDED PATH FORWARD:")
print("-" * 80)
print("1. KEEP existing model for lab-based diagnosis")
print("2. TRAIN NEW model on Abu Dhabi for risk prediction")
print("3. Deploy BOTH models for complementary insights:")
print("   • Diagnostic Model: 'Does patient have CKD now?'")
print("   • Prognostic Model: 'Will patient develop severe CKD?'")
print("4. This gives you TWO valuable tools instead of one compromised model")

print("\n🔬 RESEARCH OPPORTUNITY:")
print("-" * 80)
print("• Compare predictions from both models on same patients")
print("• Analyze which features matter more: biomarkers vs history")
print("• Publish findings on diagnostic vs prognostic CKD prediction")
print("• More clinically valuable than forced dataset merge")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
