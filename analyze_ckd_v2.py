import pandas as pd
import joblib
import numpy as np

# Load datasets
print("="*80)
print("COMPREHENSIVE CKD-DATASET-V2 COMPATIBILITY ANALYSIS")
print("="*80)

# 1. Load CKD-v2 dataset
try:
    ckd_v2 = pd.read_csv('ckd-dataset-v2.csv')
    # Clean column names
    ckd_v2.columns = ckd_v2.columns.str.strip()
    
    print("\n[1] CKD-DATASET-V2 OVERVIEW")
    print("-" * 80)
    print(f"Rows: {len(ckd_v2)}")
    print(f"Columns: {len(ckd_v2.columns)}")
    print(f"\nColumn Names:")
    for i, col in enumerate(ckd_v2.columns, 1):
        print(f"  {i:2d}. {col}")
    
    print(f"\nData Types:")
    print(ckd_v2.dtypes)
    
    print(f"\nMissing Values:")
    missing = ckd_v2.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("No missing values")
    
    print(f"\nFirst 5 Rows:")
    print(ckd_v2.head())
    
    # Check for target variable
    target_candidates = ['classification', 'class', 'target', 'label', 'ckd']
    target_col = None
    for col in target_candidates:
        if col in ckd_v2.columns:
            target_col = col
            break
    
    if target_col:
        print(f"\nTarget Variable ({target_col}) Distribution:")
        print(ckd_v2[target_col].value_counts())
        print(f"\nClass Balance:")
        print(ckd_v2[target_col].value_counts(normalize=True) * 100)
    else:
        print("\n⚠️  WARNING: Could not identify target variable!")
    
except Exception as e:
    print(f"Error loading CKD-v2 dataset: {e}")
    exit(1)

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

print("\nCOMPARING FEATURES:")
print("-" * 80)

# Check exact matches
exact_matches = []
missing_features = []
ckd_v2_cols_lower = [col.lower() for col in ckd_v2.columns]

for feat in selected_features:
    meaning = feature_meanings[feat]
    
    if feat in ckd_v2.columns:
        exact_matches.append((feat, feat, meaning, 'EXACT MATCH'))
    elif feat.lower() in ckd_v2_cols_lower:
        # Case-insensitive match
        idx = ckd_v2_cols_lower.index(feat.lower())
        actual_col = ckd_v2.columns[idx]
        exact_matches.append((feat, actual_col, meaning, 'CASE MISMATCH'))
    else:
        missing_features.append((feat, meaning))

print(f"\n✅ FOUND FEATURES: {len(exact_matches)}/10")
for orig, ckd_col, meaning, status in exact_matches:
    print(f"  • {orig:5s} ({meaning:30s}) → {ckd_col} [{status}]")

print(f"\n❌ MISSING FEATURES: {len(missing_features)}/10")
for feat, meaning in missing_features:
    print(f"  • {feat:5s} ({meaning:30s}) → NOT FOUND")

# 5. Statistical Comparison (only for matched features)
if len(exact_matches) > 0:
    print("\n[5] STATISTICAL COMPARISON OF OVERLAPPING FEATURES")
    print("-" * 80)
    
    for orig_feat, ckd_v2_feat, meaning, status in exact_matches:
        try:
            print(f"\n{meaning} ({orig_feat} vs {ckd_v2_feat}):")
            
            # Original dataset
            orig_data = kidney_disease[orig_feat]
            if pd.api.types.is_numeric_dtype(orig_data):
                print(f"  Original Dataset:")
                print(f"    Mean: {orig_data.mean():.2f}, Std: {orig_data.std():.2f}")
                print(f"    Range: [{orig_data.min():.2f}, {orig_data.max():.2f}]")
            else:
                print(f"  Original Dataset: {orig_data.value_counts().to_dict()}")
            
            # CKD-v2 dataset
            ckd_v2_data = ckd_v2[ckd_v2_feat]
            if pd.api.types.is_numeric_dtype(ckd_v2_data):
                print(f"  CKD-v2 Dataset:")
                print(f"    Mean: {ckd_v2_data.mean():.2f}, Std: {ckd_v2_data.std():.2f}")
                print(f"    Range: [{ckd_v2_data.min():.2f}, {ckd_v2_data.max():.2f}]")
                
                # Check for unit differences
                mean_ratio = ckd_v2_data.mean() / orig_data.mean() if orig_data.mean() != 0 else 0
                if mean_ratio > 5 or mean_ratio < 0.2:
                    print(f"  ⚠️  WARNING: Significant value difference detected (ratio: {mean_ratio:.2f})!")
            else:
                print(f"  CKD-v2 Dataset: {ckd_v2_data.value_counts().to_dict()}")
        except Exception as e:
            print(f"  Error comparing {orig_feat}: {e}")

# 6. Dataset Characteristics Comparison
print("\n[6] DATASET CHARACTERISTICS COMPARISON")
print("="*80)

print("\nDataset Sizes:")
print(f"  Original:    400 samples")
print(f"  CKD-v2:      {len(ckd_v2)} samples")
print(f"  Difference:  {abs(len(ckd_v2) - 400)} samples ({'+' if len(ckd_v2) > 400 else '-'}{abs(len(ckd_v2) - 400)/400*100:.1f}%)")

if target_col:
    print(f"\nTarget Variable:")
    print(f"  Original:    'classification' (ckd/notckd)")
    print(f"  CKD-v2:      '{target_col}'")
    print(f"  Original Distribution: {kidney_disease['classification'].value_counts().to_dict()}")
    print(f"  CKD-v2 Distribution:   {ckd_v2[target_col].value_counts().to_dict()}")

# 7. Compatibility Assessment
print("\n[7] COMPATIBILITY ASSESSMENT")
print("="*80)

compatibility_score = len(exact_matches) * 10  # Out of 100

print(f"\n📊 COMPATIBILITY SCORE: {len(exact_matches)}/10 ({compatibility_score}%)")
print("-" * 80)

if len(exact_matches) >= 9:
    print("🟢 HIGHLY COMPATIBLE - Excellent match!")
    compatibility_level = "EXCELLENT"
elif len(exact_matches) >= 7:
    print("🟡 MODERATELY COMPATIBLE - Good potential for merging")
    compatibility_level = "GOOD"
elif len(exact_matches) >= 5:
    print("🟠 PARTIALLY COMPATIBLE - Possible but requires careful handling")
    compatibility_level = "MODERATE"
elif len(exact_matches) >= 3:
    print("🔴 POORLY COMPATIBLE - Significant limitations")
    compatibility_level = "POOR"
else:
    print("⚫ INCOMPATIBLE - Not suitable for merging")
    compatibility_level = "INCOMPATIBLE"

# 8. Merging Feasibility
print("\n[8] MERGING FEASIBILITY ANALYSIS")
print("="*80)

if len(exact_matches) == 10:
    print("\n✅ DIRECT MERGING: FULLY FEASIBLE")
    print("-" * 80)
    print("All required features present!")
    print("Recommendations:")
    print("  1. Verify data types and units are consistent")
    print("  2. Check for duplicate records")
    print("  3. Harmonize target variable encoding")
    print("  4. Merge datasets using pd.concat() or pd.merge()")
    print("  5. Retrain model on combined dataset")
    
elif len(exact_matches) >= 8:
    print("\n🟡 DIRECT MERGING: FEASIBLE WITH MINOR ADJUSTMENTS")
    print("-" * 80)
    print(f"Missing {10 - len(exact_matches)} feature(s): {[f[0] for f in missing_features]}")
    print("Options:")
    print("  Option A: Impute missing features (if only 1-2 missing)")
    print("  Option B: Retrain model excluding missing features")
    print("  Option C: Use only CKD-v2 for retraining (if larger dataset)")
    
elif len(exact_matches) >= 5:
    print("\n⚠️  DIRECT MERGING: RISKY")
    print("-" * 80)
    print(f"Only {len(exact_matches)}/10 features available")
    print(f"Missing critical features: {[f[0] for f in missing_features]}")
    print("Recommendations:")
    print("  • Better to use as separate dataset for new model")
    print("  • Or combine only common features and retrain")
    print("  • Imputing 50%+ features is not recommended")

else:
    print("\n❌ DIRECT MERGING: NOT FEASIBLE")
    print("-" * 80)
    print(f"Too few matching features ({len(exact_matches)}/10)")
    print("Recommendation: Use as separate dataset or discard")

# 9. Additional Analysis
print("\n[9] ADDITIONAL FEATURES IN CKD-V2")
print("="*80)

additional_features = [col for col in ckd_v2.columns if col.lower() not in [f.lower() for f in selected_features] and col != target_col]
if additional_features:
    print(f"\nFound {len(additional_features)} additional features:")
    for feat in additional_features:
        print(f"  • {feat}")
else:
    print("\nNo additional features (exact subset of original)")

# 10. Check if this is the same dataset
print("\n[10] DATASET IDENTITY CHECK")
print("="*80)

# Check if column names match original
orig_cols_set = set([col.lower() for col in kidney_disease.columns])
ckd_v2_cols_set = set([col.lower() for col in ckd_v2.columns])

if orig_cols_set == ckd_v2_cols_set:
    print("\n🔍 IMPORTANT: This appears to be the SAME dataset as kidney_disease.csv!")
    print("   (Identical column structure)")
    
    # Check if data is also the same
    if len(kidney_disease) == len(ckd_v2):
        print("   ⚠️  Same number of rows - might be duplicate!")
        print(f"      Original: {len(kidney_disease)} rows")
        print(f"      CKD-v2:   {len(ckd_v2)} rows")
else:
    print("\n✓ This is a DIFFERENT dataset (different structure)")
    print(f"   Original columns: {len(kidney_disease.columns)}")
    print(f"   CKD-v2 columns:   {len(ckd_v2.columns)}")

# 11. Final Recommendations
print("\n[11] FINAL RECOMMENDATIONS")
print("="*80)

if compatibility_level == "EXCELLENT":
    print("\n🎯 RECOMMENDED ACTION: MERGE AND RETRAIN")
    print("-" * 80)
    print("1. Verify no duplicate records between datasets")
    print("2. Standardize feature encoding (text vs numeric)")
    print("3. Merge using: combined = pd.concat([kidney_disease, ckd_v2], ignore_index=True)")
    print("4. Clean combined data (handle missing values, outliers)")
    print("5. Retrain model on larger dataset")
    print(f"6. Expected combined size: ~{len(kidney_disease) + len(ckd_v2)} samples")
    print("7. Re-run RFECV to confirm feature selection")
    print("8. Validate on holdout test set")

elif compatibility_level == "GOOD":
    print("\n🎯 RECOMMENDED ACTION: CONDITIONAL MERGE")
    print("-" * 80)
    print("1. Assess importance of missing features using SHAP values")
    print("2. If missing features are low importance: safe to merge")
    print("3. If missing features are high importance: either impute or retrain without them")
    print("4. Consider training ensemble of models (with/without missing features)")

elif compatibility_level == "MODERATE":
    print("\n🎯 RECOMMENDED ACTION: SEPARATE MODEL OR SUBSET MERGE")
    print("-" * 80)
    print("1. Option A: Train new model on CKD-v2 common features only")
    print("2. Option B: Use CKD-v2 for validation/testing of current model (partial features)")
    print("3. Option C: Merge only overlapping features, retrain with different architecture")

elif compatibility_level == "POOR":
    print("\n🎯 RECOMMENDED ACTION: USE AS SEPARATE DATASET")
    print("-" * 80)
    print("1. Train completely new model on CKD-v2 dataset")
    print("2. Use different feature set appropriate to available data")
    print("3. Compare performance with original model")
    print("4. Keep both models for different use cases")

else:
    print("\n🎯 RECOMMENDED ACTION: DISCARD OR INVESTIGATE FURTHER")
    print("-" * 80)
    print("1. Dataset too incompatible for meaningful merge")
    print("2. Check if dataset documentation explains differences")
    print("3. May be designed for different prediction task")
    print("4. Consider seeking other datasets instead")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)

print("\n💡 NEXT STEPS:")
print("-" * 80)
print("Based on the analysis above, decide whether to:")
print("  [ ] Merge with original dataset")
print("  [ ] Train separate model")
print("  [ ] Use for validation only")
print("  [ ] Discard and seek alternatives")
print("\nRefer to compatibility score and recommendations for guidance.")
