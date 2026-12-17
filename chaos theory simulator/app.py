
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy.integrate import solve_ivp

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="Chaos Theory Simulator",
    page_icon="🌀",
    layout="wide"
)

st.title("🌀 Nonlinear Dynamical Systems & Chaos Theory Simulator")

st.markdown("""
Explore nonlinear mathematical systems, chaotic behaviour,
the Butterfly Effect, and sensitivity to initial conditions.
""")

st.divider()

# --------------------------------
# SIDEBAR
# --------------------------------
st.sidebar.header("Simulation Settings")

model = st.sidebar.selectbox(
    "Select Mathematical Model",
    ["Logistic Map", "Lorenz Attractor"]
)

# --------------------------------
# LOGISTIC MAP
# --------------------------------
def logistic_map(r, x0, iterations):
    values = np.zeros(iterations)
    values[0] = x0

    for i in range(1, iterations):
        values[i] = r * values[i - 1] * (1 - values[i - 1])

    return values


# --------------------------------
# LORENZ SYSTEM
# --------------------------------
def lorenz_system(t, state, sigma, rho, beta):
    x, y, z = state

    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z

    return [dx, dy, dz]


def simulate_lorenz(initial, sigma, rho, beta, duration):
    solution = solve_ivp(
        lorenz_system,
        (0, duration),
        initial,
        args=(sigma, rho, beta),
        method="RK45",
        max_step=0.02,
        rtol=1e-8,
        atol=1e-10
    )

    return solution


# --------------------------------
# LOGISTIC MAP DASHBOARD
# --------------------------------
if model == "Logistic Map":

    st.header("Logistic Map Simulation")

    col1, col2, col3 = st.columns(3)

    with col1:
        r = st.slider("Growth Parameter (r)", 0.0, 4.0, 3.7)

    with col2:
        x0 = st.slider("Initial Population (x₀)", 0.01, 0.99, 0.2)

    with col3:
        iterations = st.slider("Iterations", 100, 2000, 500)

    values = logistic_map(r, x0, iterations)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=values,
        mode="lines",
        name="Population"
    ))

    fig.update_layout(
        title="Logistic Map Over Time",
        xaxis_title="Iteration",
        yaxis_title="Population",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Bifurcation diagram
    st.subheader("Bifurcation Diagram")

    r_values = np.linspace(2.5, 4.0, 600)
    bifurcation_x = []
    bifurcation_r = []

    for parameter in r_values:
        x = 0.2

        for _ in range(500):
            x = parameter * x * (1 - x)

        for _ in range(100):
            x = parameter * x * (1 - x)
            bifurcation_r.append(parameter)
            bifurcation_x.append(x)

    bif_fig = go.Figure(go.Scattergl(
        x=bifurcation_r,
        y=bifurcation_x,
        mode="markers",
        marker=dict(size=1, opacity=0.5)
    ))

    bif_fig.update_layout(
        title="Logistic Map Bifurcation Diagram",
        xaxis_title="Growth Parameter (r)",
        yaxis_title="Population",
        template="plotly_dark"
    )

    st.plotly_chart(bif_fig, use_container_width=True)


# --------------------------------
# LORENZ ATTRACTOR DASHBOARD
# --------------------------------
elif model == "Lorenz Attractor":

    st.header("Lorenz Attractor Simulation")

    col1, col2, col3 = st.columns(3)

    with col1:
        sigma = st.slider("Sigma (σ)", 1.0, 20.0, 10.0)

    with col2:
        rho = st.slider("Rho (ρ)", 1.0, 50.0, 28.0)

    with col3:
        beta = st.slider("Beta (β)", 0.1, 5.0, 2.667)

    duration = st.slider("Simulation Duration", 5, 100, 40)

    initial = [1.0, 1.0, 1.0]

    solution = simulate_lorenz(
        initial, sigma, rho, beta, duration
    )

    x = solution.y[0]
    y = solution.y[1]
    z = solution.y[2]

    fig = go.Figure()

    fig.add_trace(go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode="lines",
        line=dict(
            width=3,
            color=z,
            colorscale="Turbo"
        ),
        name="Lorenz Trajectory"
    ))

    fig.update_layout(
        title="Lorenz Strange Attractor",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z"
        ),
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Simulation Information")

    st.write(f"**Total time points:** {len(solution.t)}")
    st.write(f"**Final X:** {x[-1]:.5f}")
    st.write(f"**Final Y:** {y[-1]:.5f}")
    st.write(f"**Final Z:** {z[-1]:.5f}")


# --------------------------------
# FOOTER
# --------------------------------
st.divider()

st.caption(
    "Academic Project | Nonlinear Dynamical Systems & Chaos Theory"
)
