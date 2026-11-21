import streamlit as st, numpy as np, matplotlib.pyplot as plt
from core.classical import linear_search
from core import grover as G, noise as Nz, analysis as A

st.set_page_config(layout="wide", page_title="Classical vs Grover Search")
st.title("Classical vs Quantum (Grover) Search")

# ---- Sidebar: shared configuration (same N, same targets for both) ----
n = st.sidebar.slider("Qubits n  (N = 2^n)", 2, 8, 4)
N = 2 ** n
targets = st.sidebar.multiselect("Target item(s)", list(range(N)), default=[N // 3])
noise_p = st.sidebar.slider("Depolarizing noise", 0.0, 0.05, 0.0, 0.005)
shots = st.sidebar.select_slider("Shots", [512, 1024, 2048, 4096], 2048)
opt = G.optimal_iters(N, max(len(targets), 1))
iters = st.sidebar.slider("Grover iterations", 0, 3 * opt, opt)
st.sidebar.caption(f"Theoretical optimum: {opt}")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Side-by-side", "Grover iterations", "Noise", "Scaling", "Summary"])

with tab1:
    left, right = st.columns(2)
    with left:
        st.subheader("Classical linear search")
        res = linear_search(list(range(N)), targets)
        st.metric("Queries", res["queries"])
        st.dataframe(res["trace"])              # step-by-step process
    with right:
        st.subheader("Grover search")
        qc = G.build(n, targets, iters)
        st.pyplot(qc.draw("mpl"))               # circuit: H, oracle, diffusion, measure
        counts = Nz.run(qc, shots, noise_p)
        st.metric("Oracle queries", iters)
        st.bar_chart(counts)                    # measurement output
        p_hit = sum(counts.get(format(t, f"0{n}b"), 0) for t in targets) / shots
        st.metric("Success probability", f"{p_hit:.1%}")    