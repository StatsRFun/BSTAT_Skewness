import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="BSTAT: Shape, Mean & Median", page_icon="📊", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.6rem; max-width: 1200px;}
.metric-card {background:#f5f3fa; border-radius:12px; padding:12px 14px; margin-top:4px;}
</style>
""", unsafe_allow_html=True)

st.title("📊 Understanding Distribution Shape")
st.write("Explore how the shape of a distribution relates to its mean and median.")

if "seed" not in st.session_state:
    st.session_state.seed = int(np.random.randint(0, 1_000_000))

if st.button("🔄 Generate New Examples", type="primary", use_container_width=True):
    st.session_state.seed = int(np.random.randint(0, 1_000_000))

rng = np.random.default_rng(st.session_state.seed)
n = 500

# The distributions are intentionally approximate examples. A fresh sample is
# generated on each refresh; all values are shifted/scaled to aid comparison.
normal = rng.normal(loc=50, scale=10, size=n)
right = rng.lognormal(mean=2.0, sigma=0.55, size=n)
right = 50 + (right - np.mean(right)) * (10 / np.std(right))
left = -rng.lognormal(mean=2.0, sigma=0.55, size=n)
left = 50 + (left - np.mean(left)) * (10 / np.std(left))

examples = [
    ("Approximately Normal", normal, "Mean ≈ Median", "#6651a6"),
    ("Right Skewed", right, "Mean > Median", "#d18a32"),
    ("Left Skewed", left, "Mean < Median", "#238b83"),
]

cols = st.columns(3, gap="large")
for col, (title, values, relationship, color) in zip(cols, examples):
    mean = float(np.mean(values))
    median = float(np.median(values))
    with col:
        st.subheader(title)
        fig, ax = plt.subplots(figsize=(4.2, 3.1))
        ax.hist(values, bins=24, color=color, alpha=0.78, edgecolor="white")
        ax.axvline(mean, color="#d62728", linewidth=2.2, linestyle="--", label=f"Mean = {mean:.1f}")
        ax.axvline(median, color="#222222", linewidth=2.2, linestyle="-", label=f"Median = {median:.1f}")
        ax.set_xlabel("Value")
        ax.set_ylabel("Frequency")
        ax.set_title("Sample histogram", fontsize=10)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=8, loc="upper right")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
        st.markdown(f"<div class='metric-card'><b>{relationship}</b><br>Mean: {mean:.2f}<br>Median: {median:.2f}</div>", unsafe_allow_html=True)

st.divider()
st.subheader("Remember")
st.markdown("- **Approximately symmetric:** mean and median are close together.\n- **Right-skewed:** the long tail extends to the right; the mean is typically greater than the median.\n- **Left-skewed:** the long tail extends to the left; the mean is typically less than the median.")
st.caption("These are simulated samples. Click Generate New Examples to see a different random sample of each distribution.")
