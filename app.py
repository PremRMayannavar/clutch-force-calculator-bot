import csv
import io
import streamlit as st

st.set_page_config(page_title="Clutch Force Calculator Bot", page_icon="⚙️", layout="wide")
st.title("⚙️ Clutch Force Calculator Bot")
st.caption("DME GenAI Activity | Multi-surface friction clutch | Uniform wear theory")

st.info("Enter the clutch design inputs. The app calculates mean friction radius, required axial force and torque-capacity check. This is a preliminary educational calculator, not a complete clutch design approval.")

with st.sidebar:
    st.header("Design inputs")
    torque = st.number_input("Required clutch torque, T (N·m)", min_value=0.001, value=150.0, step=10.0)
    mu = st.number_input("Coefficient of friction, μ", min_value=0.001, max_value=1.0, value=0.30, step=0.01, format="%.3f")
    z = st.number_input("Number of friction surfaces, z", min_value=1, value=4, step=1)
    ri = st.number_input("Inner friction radius, ri (mm)", min_value=0.1, value=60.0, step=5.0)
    ro = st.number_input("Outer friction radius, ro (mm)", min_value=0.2, value=100.0, step=5.0)

if ro <= ri:
    st.error("Invalid geometry: outer radius must be greater than inner radius.")
    st.stop()

rm = (ro + ri) / 2.0
axial_force = (torque * 1000.0) / (int(z) * mu * rm)
torque_check = (int(z) * mu * axial_force * rm) / 1000.0

left, right = st.columns([1, 1.4])
with left:
    st.subheader("Entered design parameters")
    st.write(f"**Required torque:** {torque:,.3f} N·m")
    st.write(f"**Coefficient of friction:** {mu:.3f}")
    st.write(f"**Friction surfaces:** {int(z)}")
    st.write(f"**Inner radius:** {ri:,.3f} mm")
    st.write(f"**Outer radius:** {ro:,.3f} mm")

with right:
    st.subheader("Calculated results")
    st.metric("Mean friction radius", f"{rm:,.2f} mm")
    st.metric("Required axial clutch force", f"{axial_force:,.2f} N")
    st.metric("Torque capacity check", f"{torque_check:,.2f} N·m")

st.divider()
st.subheader("Calculation method")
st.markdown("**Uniform wear theory**")
st.latex(r"R_m = \frac{r_o+r_i}{2}")
st.latex(r"T = z\,\mu\,W\,R_m")
st.latex(r"W = \frac{T\times 1000}{z\,\mu\,R_m}")
st.caption("Torque is converted from N·m to N·mm. W is axial force in N; radii are in mm.")

st.subheader("Step-by-step substitution")
st.code(
    f"Rm = ({ro:.3f} + {ri:.3f}) / 2 = {rm:.3f} mm\n"
    f"W = ({torque:.3f} × 1000) / ({int(z)} × {mu:.3f} × {rm:.3f})\n"
    f"W = {axial_force:.3f} N\n"
    f"Torque capacity check = {torque_check:.3f} N·m",
    language="text"
)

rows = [
    ("Required torque (N·m)", torque),
    ("Coefficient of friction", mu),
    ("Number of friction surfaces", int(z)),
    ("Inner radius (mm)", ri),
    ("Outer radius (mm)", ro),
    ("Mean friction radius (mm)", rm),
    ("Required axial force (N)", axial_force),
    ("Torque capacity check (N·m)", torque_check),
    ("Theory", "Uniform wear"),
]
buffer = io.StringIO()
writer = csv.writer(buffer)
writer.writerow(["Parameter", "Value"])
writer.writerows(rows)
st.download_button("⬇️ DOWNLOAD RESULTS AS CSV", buffer.getvalue(),
                   file_name="clutch_force_calculation_results.csv",
                   mime="text/csv", use_container_width=True)

with st.expander("Assumptions and limitations"):
    st.markdown(
        "- Uniform wear theory is used; mean friction radius = (ro + ri) / 2.\n"
        "- All friction interfaces have the same coefficient of friction.\n"
        "- The entered number is the number of active friction interfaces.\n"
        "- Thermal capacity, wear life, plate stresses, spline strength, engagement dynamics, "
        "tolerances and manufacturer-specific limits are not checked.\n"
        "- Verify inputs and requirements before using results in an actual product."
    )

st.caption("DME GenAI Activity | Clutch Force Calculator Bot | Python + Streamlit")
