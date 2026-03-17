# PhysioNet Database Access Guide

## MIMIC-III, MIMIC-IV, and eICU - Complete Access Instructions

---

## 📋 Overview

**CAN YOU GET ACCESS?** ✅ **YES** - These are publicly available research databases, BUT with credentialing requirements.

### What You Get:

- **MIMIC-III**: 40,000+ ICU patients (2001-2012) from Beth Israel Deaconess Medical Center
- **MIMIC-IV**: 50,000+ ICU patients (2008-2019) - Newer, larger, better structured
- **eICU**: 200,000+ ICU admissions from 200+ hospitals across USA

### Key Points:

- ✅ **FREE** - No cost for academic/research use
- ✅ **Publicly Available** - Anyone can apply
- ⏰ **Takes 1-2 weeks** to get approved
- 📚 **Requires Training** - Must complete ethics course (CITI)
- 🎓 **No Institutional Affiliation Required** - Individuals can apply
- 📝 **Data Use Agreement** - Must sign legal agreement

---

## 🚀 Step-by-Step Access Process

### **STEP 1: Create PhysioNet Account** (5 minutes)

1. Go to: https://physionet.org/
2. Click "Register" (top right)
3. Fill out the form:
   - Name
   - Email (preferably institutional, but personal works too)
   - Organization (can be "Independent Researcher" if no affiliation)
   - Country
4. Verify your email
5. ✅ **Account created!**

---

### **STEP 2: Complete CITI Training** (4-8 hours)

**What is CITI?**

- Collaborative Institutional Training Initiative
- Research ethics training required for human subjects data
- One-time requirement, valid for 3 years

**How to Complete:**

1. Go to: https://about.citiprogram.org/
2. Click "Register" → Select "Create Account"
3. Choose Organization:
   - If affiliated: Select your institution
   - If independent: Select "Not affiliated with a participating institution"
4. Complete registration
5. Select course: **"Data or Specimens Only Research"**
   - This is the required course for PhysioNet
   - NOT "Biomedical Research" (that's for clinical trials)
6. Complete all modules (typically 12-16 modules)
   - Each module: 10-30 minutes
   - Quiz at end of each module
   - Need 80% to pass
   - Can retake if needed
7. Download your **CITI Completion Report** (PDF)
   - Must show completion of "Data or Specimens Only Research"
   - Valid for 3 years

**⏰ Time Required:** 4-8 hours (can split over multiple days)
**💰 Cost:** FREE

---

### **STEP 3: Apply for Credentialing on PhysioNet** (15 minutes)

1. Log in to PhysioNet: https://physionet.org/
2. Go to Settings → Credentialing: https://physionet.org/settings/credentialing/
3. Fill out credentialing application:

   - **Training Course:** Upload CITI completion report (PDF)
   - **Reference Email:** Provide someone who can verify your identity
     - Can be: Supervisor, professor, colleague, manager
     - They will receive automated email asking to confirm you are who you say
     - Takes 2 minutes for them to respond
   - **Research Summary:** Brief description of your research (2-3 sentences)
     - Example: _"Developing machine learning models for chronic kidney disease prediction using electronic health record data. Seeking to validate models on large-scale ICU cohorts and extract CKD patient features from MIMIC databases."_
   - **Agree to Data Use Agreement:**
     - Will not attempt to re-identify patients
     - Will not share data with unauthorized parties
     - Will cite database in publications
     - Will report any data security issues

4. Submit application
5. Wait for reference to respond (usually within 1 day)
6. PhysioNet reviews (1-2 weeks)
7. ✅ **You receive approval email!**

**⏰ Approval Time:** 1-2 weeks after submission
**💰 Cost:** FREE

---

### **STEP 4: Request Access to Specific Databases** (5 minutes each)

Once credentialed, you can request access to specific databases:

#### **Option A: MIMIC-IV (Recommended - Newest Version)**

1. Go to: https://physionet.org/content/mimiciv/
2. Click "Request Access" (requires credentialing)
3. Sign database-specific Data Use Agreement
4. Explain your research purpose (2-3 sentences)
5. Submit
6. **Instant approval** (since you're already credentialed)
7. ✅ **Download access granted!**

**Database Size:** ~50 GB compressed
**Patients:** 50,000+ ICU admissions
**Time Period:** 2008-2019
**Best For:** Most recent data, best structure

#### **Option B: MIMIC-III (Older but widely used)**

1. Go to: https://physionet.org/content/mimiciii/
2. Same process as MIMIC-IV
3. Many research papers use this (better for comparison)

**Database Size:** ~45 GB compressed  
**Patients:** 40,000+ ICU admissions
**Time Period:** 2001-2012
**Best For:** Comparing with published literature

#### **Option C: eICU (Multi-center data)**

1. Go to: https://physionet.org/content/eicu-crd/
2. Same process as MIMIC-IV
3. Multiple hospitals (more generalizable)

**Database Size:** ~20 GB compressed
**Patients:** 200,000+ ICU admissions  
**Hospitals:** 200+ hospitals across USA
**Best For:** Multi-center validation, geographic diversity

---

### **STEP 5: Download the Data** (Hours to days depending on internet)

**Download Methods:**

#### **Method 1: Web Browser (Simple)**

```
1. Once approved, go to Files section
2. Click "Download Zip" for full database
3. Wait... (50GB takes time)
```

**Pros:** Simple, no setup
**Cons:** Slow, may timeout, no resume

#### **Method 2: wget (Better)**

```bash
# Install wget (if not already)
# On Windows: Use Git Bash or install wget

wget -r -N -c -np --user YOUR_USERNAME --ask-password https://physionet.org/files/mimiciv/2.2/

# -r: recursive download
# -N: only download newer files
# -c: resume if interrupted
# -np: don't go to parent directories
```

**Pros:** Can resume, faster, automated
**Cons:** Requires command line

#### **Method 3: Google Cloud (Fastest)**

MIMIC datasets are also available on Google Cloud for free compute:

```
https://console.cloud.google.com/marketplace/product/gcp-public-data-mimic/mimic-iv
```

**Pros:** No download, instant query access, free querying
**Cons:** Need Google Cloud account (free tier works)

---

## 💾 What You'll Get

### File Structure (MIMIC-IV Example):

```
mimiciv/
├── hosp/                    # Hospital-level data
│   ├── admissions.csv       # Admission details
│   ├── patients.csv         # Demographics
│   ├── diagnoses_icd.csv    # ICD diagnosis codes
│   ├── labevents.csv        # Lab results ⭐ (Most important for you)
│   ├── prescriptions.csv    # Medications
│   └── ...
├── icu/                     # ICU-level data
│   ├── chartevents.csv      # Vital signs (time-series)
│   ├── inputevents.csv      # Fluid/medication inputs
│   └── ...
└── note/                    # Clinical notes
    └── discharge.csv        # Discharge summaries
```

### For CKD Prediction, You Need:

**From `labevents.csv`:**

- Creatinine (serum)
- Hemoglobin
- Albumin
- Specific gravity (may be limited)
- Sodium
- Other lab values

**From `diagnoses_icd.csv`:**

- ICD-10: N18.\* (CKD stages)
- ICD-9: 585.\* (CKD)
- E11.\* (Diabetes)
- I10 (Hypertension)

**From `patients.csv`:**

- Age
- Gender

---

## 🔍 Extracting CKD Patients

### Basic SQL Query (After loading into database):

```sql
-- Find all patients with CKD diagnosis
WITH ckd_patients AS (
    SELECT DISTINCT subject_id
    FROM mimiciv_hosp.diagnoses_icd
    WHERE icd_code LIKE 'N18%'      -- CKD (ICD-10)
       OR icd_code LIKE '585%'       -- CKD (ICD-9)
)

-- Get their lab values
SELECT
    p.subject_id,
    p.gender,
    p.anchor_age AS age,

    -- Lab values (get most recent before admission)
    MAX(CASE WHEN itemid = 50912 THEN valuenum END) AS creatinine_mg_dl,
    MAX(CASE WHEN itemid = 51222 THEN valuenum END) AS hemoglobin_g_dl,
    MAX(CASE WHEN itemid = 50862 THEN valuenum END) AS albumin_g_dl,
    MAX(CASE WHEN itemid = 50824 THEN valuenum END) AS sodium_mEq_L,
    -- Add more lab codes as needed

    -- Comorbidities (from diagnoses)
    MAX(CASE WHEN d.icd_code LIKE 'E11%' OR d.icd_code LIKE '250%' THEN 1 ELSE 0 END) AS diabetes,
    MAX(CASE WHEN d.icd_code LIKE 'I10%' OR d.icd_code LIKE '401%' THEN 1 ELSE 0 END) AS hypertension

FROM mimiciv_hosp.patients p
JOIN ckd_patients ckd ON p.subject_id = ckd.subject_id
LEFT JOIN mimiciv_hosp.labevents l ON p.subject_id = l.subject_id
LEFT JOIN mimiciv_hosp.diagnoses_icd d ON p.subject_id = d.subject_id
GROUP BY p.subject_id, p.gender, p.anchor_age;
```

### Lab Value Mappings (MIMIC-IV):

| Feature          | MIMIC Item ID      | Your Feature Name     |
| ---------------- | ------------------ | --------------------- |
| Creatinine       | 50912              | sc (serum creatinine) |
| Hemoglobin       | 51222              | hemo                  |
| Albumin          | 50862              | al                    |
| Sodium           | 50824              | sod                   |
| Glucose          | 50931              | bgr (blood glucose)   |
| RBC Count        | 51279              | rc                    |
| PCV/Hematocrit   | 51221              | pcv                   |
| Specific Gravity | (Limited in MIMIC) | sg                    |

---

## ⚠️ Challenges You'll Face

### 1. **Complex Database Structure**

- **Problem:** 200+ tables, millions of rows
- **Solution:** Start with pre-built concepts (https://github.com/MIT-LCP/mimic-code)
- **Time:** 1 week to understand structure

### 2. **Time-Series Data**

- **Problem:** Multiple measurements per patient over time
- **Solution:** Aggregate (take first value, last value, median, etc.)
- **Time:** 2-3 days coding

### 3. **Missing Data**

- **Problem:** Not all patients have all lab tests
- **Solution:** Same imputation strategies as your current model
- **Time:** 1 day

### 4. **Different Population**

- **Problem:** ICU patients are sicker than general CKD population
- **Solution:** Use for external validation, not merging
- **Time:** N/A (just be aware)

### 5. **Lab Unit Conversions**

- **Problem:** Different units than your dataset
- **Solution:** Convert (e.g., μmol/L → mg/dL for creatinine)
- **Time:** 1 day

### 6. **Feature Engineering**

- **Problem:** Creating binary yes/no from diagnosis codes
- **Solution:** Check if ICD code exists → 1, else → 0
- **Time:** 2 days

---

## 📊 Realistic Extraction Results

### Expected CKD Cohort Size:

- **MIMIC-III:** ~3,000-5,000 patients with CKD diagnosis
- **MIMIC-IV:** ~4,000-6,000 patients with CKD diagnosis
- **eICU:** ~10,000-15,000 patients with CKD diagnosis

### Feature Availability (Your 10 features):

| Feature               | Availability in MIMIC     |
| --------------------- | ------------------------- |
| sg (specific gravity) | ❌ Rarely measured in ICU |
| al (albumin)          | ✅ Widely available       |
| bgr (blood glucose)   | ✅ Widely available       |
| sc (creatinine)       | ✅ Widely available       |
| sod (sodium)          | ✅ Widely available       |
| hemo (hemoglobin)     | ✅ Widely available       |
| pcv (hematocrit)      | ✅ Widely available       |
| rc (RBC count)        | ✅ Widely available       |
| htn (hypertension)    | ✅ From diagnosis codes   |
| dm (diabetes)         | ✅ From diagnosis codes   |

**Realistic Match:** 9/10 features (missing specific gravity)

---

## 🎯 Recommended Approach for Your Project

### **Option 1: External Validation Only** ⭐ (Recommended)

**Goal:** Validate your existing model on MIMIC data (don't merge)

**Steps:**

1. Get credentialed (1-2 weeks)
2. Download MIMIC-IV (1-2 days)
3. Extract CKD cohort with your 10 features (1 week)
4. Test your trained model on MIMIC data (1 day)
5. Report: "Model validated on 4,000+ ICU patients"

**Benefits:**

- ✅ Proves generalization to different population
- ✅ No retraining needed
- ✅ High publication value
- ✅ Clear methodology

**Total Time:** 3-4 weeks

---

### **Option 2: Merge Datasets** (More Complex)

**Goal:** Add MIMIC patients to training set

**Steps:**

1. Same as Option 1
2. Align feature distributions
3. Handle ICU population bias
4. Retrain model on combined data
5. Validate on held-out test set

**Benefits:**

- ✅ Larger training set (400 → 4,400)
- ✅ More diverse population

**Challenges:**

- ⚠️ ICU patients sicker (selection bias)
- ⚠️ Missing specific gravity (9/10 features only)
- ⚠️ Different data quality/completeness
- ⚠️ Risk of degrading model performance

**Total Time:** 5-6 weeks

---

## 💡 My Recommendation

### **Best Path Forward:**

**Phase 1: CTGAN Synthetic Data (THIS WEEK)**

- Generate 1,600 synthetic samples → 2,000 total
- Quick, validated, low-risk

**Phase 2: MIMIC External Validation (WEEKS 2-5)**

- Apply for PhysioNet access now (parallel to Phase 1)
- Extract CKD cohort from MIMIC-IV
- Validate your model on MIMIC data
- Report: "98% accuracy on original data, 95%+ on external validation"

**Phase 3: Hospital Collaboration (MONTHS 3-6)**

- For true production-quality model
- 1,000-3,000 additional real-world patients

### Why This Order?

1. **CTGAN first:** Immediate results (2,000 samples in days)
2. **MIMIC next:** External validation = publication value
3. **Hospital last:** Real-world data = deployment quality

**Total Timeline:**

- Week 1: 2,000 samples (synthetic)
- Week 5: External validation (MIMIC)
- Month 6: 3,000-5,000 total samples (hospital + synthetic + original)

---

## 📝 Summary Table

| Database      | Access Time | Cost | Samples           | Best Use                |
| ------------- | ----------- | ---- | ----------------- | ----------------------- |
| **MIMIC-III** | 1-2 weeks   | FREE | 3,000-5,000 CKD   | Literature comparison   |
| **MIMIC-IV**  | 1-2 weeks   | FREE | 4,000-6,000 CKD   | External validation ⭐  |
| **eICU**      | 1-2 weeks   | FREE | 10,000-15,000 CKD | Multi-center validation |
| **Hospital**  | 3-6 months  | FREE | 1,000-3,000 CKD   | Production model        |
| **CTGAN**     | 1 week      | FREE | Unlimited         | Immediate expansion ⭐  |

---

## 🚀 Start NOW

### Action Items (In Order):

**TODAY:**

1. ✅ Create PhysioNet account (5 min)
2. ✅ Register for CITI training (10 min)
3. ✅ Start CITI modules (can do over several days)

**THIS WEEK:** 4. ✅ Implement CTGAN (while waiting for CITI) 5. ✅ Finish CITI training (4-8 hours total) 6. ✅ Submit PhysioNet credentialing application

**WEEK 2:** 7. ✅ Get approved for PhysioNet 8. ✅ Request MIMIC-IV access 9. ✅ Start downloading database

**WEEK 3-4:** 10. ✅ Extract CKD cohort from MIMIC-IV 11. ✅ Validate your model on MIMIC data 12. ✅ Write up external validation results

**Result:**

- **2,000 samples** (400 real + 1,600 synthetic) by end of Week 1
- **External validation** on 4,000+ ICU patients by end of Week 4
- **Publication-ready** results by end of Month 1

---

## ❓ FAQ

**Q: Do I need institutional affiliation?**
A: No! Independent researchers can apply.

**Q: Can I use this for commercial purposes?**
A: No. Only research/educational use. Need separate license for commercial.

**Q: How long is credentialing valid?**
A: 3 years (must renew CITI training)

**Q: Can I share the data?**
A: No. Each person must get credentialed. You can share code/models but not raw data.

**Q: What if my reference doesn't respond?**
A: Contact them directly. PhysioNet needs confirmation within 2 weeks.

**Q: Can I publish papers using MIMIC?**
A: Yes! Must cite: Johnson et al. (2023) MIMIC-IV database.

**Q: Is programming knowledge required?**
A: Yes. Need Python/SQL to extract data. Pre-built code available on GitHub.

---

## 📚 Resources

- **PhysioNet:** https://physionet.org/
- **CITI Training:** https://about.citiprogram.org/
- **MIMIC Code Repository:** https://github.com/MIT-LCP/mimic-code
- **MIMIC-IV Documentation:** https://mimic.mit.edu/
- **Tutorials:** https://mimic.mit.edu/docs/gettingstarted/

---

**BOTTOM LINE:**
✅ **YES, you CAN get access to MIMIC/eICU databases**
✅ **FREE for research use**
✅ **Takes 1-2 weeks to get approved**
✅ **Best used for external validation, not merging**
✅ **START TODAY** - Create account and begin CITI training while implementing CTGAN

**Questions? Ask me anything about the access process!**
