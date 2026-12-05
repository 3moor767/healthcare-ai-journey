# 🩺 Healthcare AI & Medical Imaging Journey

A structured Python portfolio building foundational data science, image processing, and machine learning skills for medical imaging applications (targeting a **2028–2029 Industrial Placement**).

## 🛠️ Tech Stack
* **Languages & Core Libraries:** Python, NumPy, Pandas, Matplotlib, PyDICOM

---

## 📂 Weekly Progress

### Week 01: DICOM Basics (`week-01-dicom-basics/`)
* **Focus:** Loading medical imaging files, inspecting DICOM headers and clinical metadata, and understanding how raw scan arrays are stored.

### Week 02: Array & Cohort Processing (`week-02-numpy-pandas/`)
* **Focus:** Manipulating 2D pixel intensity arrays with **NumPy** and filtering structured patient cohort records (`patient_id`, `diagnosis`, `age`, `confidence_score`) with **Pandas**.

### Week 03: Scan & Cohort Visualization (`week-03-matplotlib-visualization/`)
* **Scripts:** `scan_visualization.py`, `cohort_visualization.py`
* **Focus:** Built multi-panel `Matplotlib` figures (`plt.subplots`) combining grayscale X-ray renders (`imshow`), pixel intensity histograms, diagnosis bar charts, and comparative age box plots after Min-Max `[0, 1]` normalisation.
* **Clinical Findings:** Identified **class imbalance** (`6` Normal vs. `2` Tumor cases) and **patient age as a confounding variable** (older patients disproportionately represented in the Tumor group), highlighting shortcut-learning risks prior to model training.

![Scan Analysis](healthcare-ai-journey/week-03-matplotlib-visualization/scan_fig.png)
![Cohort Summary](healthcare-ai-journey/week-03-matplotlib-visualization/cohort_fig.png)

---

## 🚀 Running the Scripts
```bash
pip install numpy pandas matplotlib pydicom
python week-03-matplotlib-visualization/scan_visualization.py
python week-03-matplotlib-visualization/cohort_visualization.py
```
