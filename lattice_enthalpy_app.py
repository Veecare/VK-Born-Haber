import streamlit as st
import pandas as pd

# Define the Born-Haber cycle data for multiple compounds
# The data includes the overall reaction, enthalpy of formation, and a list of steps.
# Each step has a name, symbol, chemical equation, value, and explanation.
# The `species` key is added to track the chemical species at each energy level.
BORN_HABER_DATA = {
    "NaCl": {
        "title": "Born-Haber Cycle for Sodium Chloride (NaCl)",
        "overall_reaction": "Na(s) + 1/2Cl₂(g) → NaCl(s)",
        "enthalpy_formation": -411,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Na(s) → Na(g)", "value": 107, "species": "Na(g) + 1/2Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion", "equation": "Na(g) → Na⁺(g) + e⁻", "value": 496, "species": "Na⁺(g) + e⁻ + 1/2Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2Cl₂(g) → Cl(g)", "value": 121.5, "species": "Na⁺(g) + Cl(g) + e⁻"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA", "equation": "Cl(g) + e⁻ → Cl⁻(g)", "value": -349, "species": "Na⁺(g) + Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Na⁺(g) + Cl⁻(g) → NaCl(s)", "value": -787, "species": "NaCl(s)"},
        ]
    },
    "MgO": {
        "title": "Born-Haber Cycle for Magnesium Oxide (MgO)",
        "overall_reaction": "Mg(s) + 1/2O₂(g) → MgO(s)",
        "enthalpy_formation": -602,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Mg(s) → Mg(g)", "value": 148, "species": "Mg(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Mg(g) → Mg⁺(g) + e⁻", "value": 738, "species": "Mg⁺(g) + e⁻ + 1/2O₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Mg⁺(g) → Mg²⁺(g) + e⁻", "value": 1451, "species": "Mg²⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "Mg²⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "Mg²⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "Mg²⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Mg²⁺(g) + O²⁻(g) → MgO(s)", "value": -3791, "species": "Mg²⁺(g) + O²⁻(g) → MgO(s)"},
        ]
    },
    "CaCl2": {
        "title": "Born-Haber Cycle for Calcium Chloride (CaCl₂)",
        "overall_reaction": "Ca(s) + Cl₂(g) → CaCl₂(s)",
        "enthalpy_formation": -796,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + Cl₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "Cl₂(g) → 2Cl(g)", "value": 243, "species": "Ca²⁺(g) + 2e⁻ + 2Cl(g)"},
            {"name": "First Electron Affinity (x2)", "symbol": "ΔH_EA", "equation": "2Cl(g) + 2e⁻ → 2Cl⁻(g)", "value": -698, "species": "Ca²⁺(g) + 2Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + 2Cl⁻(g) → CaCl₂(s)", "value": -2254, "species": "CaCl₂(s)"},
        ]
    },
    "Na2O": {
        "title": "Born-Haber Cycle for Sodium Oxide (Na₂O)",
        "overall_reaction": "2Na(s) + 1/2O₂(g) → Na₂O(s)",
        "enthalpy_formation": -414,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation) (x2)", "symbol": "ΔH_sub", "equation": "2Na(s) → 2Na(g)", "value": 214, "species": "2Na(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy (x2)", "symbol": "ΔH_ion", "equation": "2Na(g) → 2Na⁺(g) + 2e⁻", "value": 992, "species": "2Na⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "2Na⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "2Na⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "2Na⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "2Na⁺(g) + O²⁻(g) → Na₂O(s)", "value": -2472, "species": "Na₂O(s)"},
        ]
    },
    "CaBr2": {
        "title": "Born-Haber Cycle for Calcium Bromide (CaBr₂)",
        "overall_reaction": "Ca(s) + Br₂(l) → CaBr₂(s)",
        "enthalpy_formation": -675,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + Br₂(l)"},
            {"name": "Enthalpy of Vaporization (Bromine)", "symbol": "ΔH_vap", "equation": "Br₂(l) → Br₂(g)", "value": 31, "species": "Ca(g) + Br₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + Br₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + Br₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "Br₂(g) → 2Br(g)", "value": 193, "species": "Ca²⁺(g) + 2e⁻ + 2Br(g)"},
            {"name": "First Electron Affinity (x2)", "symbol": "ΔH_EA", "equation": "2Br(g) + 2e⁻ → 2Br⁻(g)", "value": -650, "species": "Ca²⁺(g) + 2Br⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + 2Br⁻(g) → CaBr₂(s)", "value": -2131, "species": "CaBr₂(s)"},
        ]
    },
    "CaO": {
        "title": "Born-Haber Cycle for Calcium Oxide (CaO)",
        "overall_reaction": "Ca(s) + 1/2O₂(g) → CaO(s)",
        "enthalpy_formation": -635,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Ca(s) → Ca(g)", "value": 178, "species": "Ca(g) + 1/2O₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Ca(g) → Ca⁺(g) + e⁻", "value": 590, "species": "Ca⁺(g) + e⁻ + 1/2O₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Ca⁺(g) → Ca²⁺(g) + e⁻", "value": 1145, "species": "Ca²⁺(g) + 2e⁻ + 1/2O₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "1/2O₂(g) → O(g)", "value": 249, "species": "Ca²⁺(g) + 2e⁻ + O(g)"},
            {"name": "First Electron Affinity", "symbol": "ΔH_EA1", "equation": "O(g) + e⁻ → O⁻(g)", "value": -141, "species": "Ca²⁺(g) + e⁻ + O⁻(g)"},
            {"name": "Second Electron Affinity", "symbol": "ΔH_EA2", "equation": "O⁻(g) + e⁻ → O²⁻(g)", "value": 744, "species": "Ca²⁺(g) + O²⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Ca²⁺(g) + O²⁻(g) → CaO(s)", "value": -3340, "species": "CaO(s)"},
        ]
    },
    "AlCl3": {
        "title": "Born-Haber Cycle for Aluminum Chloride (AlCl₃)",
        "overall_reaction": "Al(s) + 3/2Cl₂(g) → AlCl₃(s)",
        "enthalpy_formation": -704,
        "steps": [
            {"name": "Enthalpy of Atomization (Sublimation)", "symbol": "ΔH_sub", "equation": "Al(s) → Al(g)", "value": 330, "species": "Al(g) + 3/2Cl₂(g)"},
            {"name": "First Ionization Energy", "symbol": "ΔH_ion1", "equation": "Al(g) → Al⁺(g) + e⁻", "value": 577, "species": "Al⁺(g) + e⁻ + 3/2Cl₂(g)"},
            {"name": "Second Ionization Energy", "symbol": "ΔH_ion2", "equation": "Al⁺(g) → Al²⁺(g) + e⁻", "value": 1817, "species": "Al²⁺(g) + 2e⁻ + 3/2Cl₂(g)"},
            {"name": "Third Ionization Energy", "symbol": "ΔH_ion3", "equation": "Al²⁺(g) → Al³⁺(g) + e⁻", "value": 2745, "species": "Al³⁺(g) + 3e⁻ + 3/2Cl₂(g)"},
            {"name": "Enthalpy of Atomization (Bond Dissociation)", "symbol": "ΔH_dis", "equation": "3/2Cl₂(g) → 3Cl(g)", "value": 364.5, "species": "Al³⁺(g) + 3e⁻ + 3Cl(g)"},
            {"name": "First Electron Affinity (x3)", "symbol": "ΔH_EA", "equation": "3Cl(g) + 3e⁻ → 3Cl⁻(g)", "value": -1047, "species": "Al³⁺(g) + 3Cl⁻(g)"},
            {"name": "Lattice Enthalpy", "symbol": "ΔH_lat", "equation": "Al³⁺(g) + 3Cl⁻(g) → AlCl₃(s)", "value": -5490.5, "species": "AlCl₃(s)"},
        ]
    }
}

# Define conceptual questions
CONCEPTUAL_QUESTIONS = [
    {
        "question": "Which of the following factors has the greatest influence on the magnitude of lattice enthalpy?",
        "options": ["Ionic radius", "Ionic charge", "Electronegativity", "Bond order"],
        "answer": "Ionic charge",
        "explanation": "Lattice enthalpy is directly proportional to the product of the ionic charges and inversely proportional to the sum of the ionic radii ($$E \\propto \\frac{q_1q_2}{r_0}$$). Because charge values are squared, they have a much greater impact on the magnitude of lattice enthalpy than ionic radii."
    },
    {
        "question": "According to Fajans' rules, which of the following compounds has the greatest covalent character?",
        "options": ["LiF", "LiI", "KF", "KI"],
        "answer": "LiI",
        "explanation": "Fajans' rules state that covalent character increases with a small, highly charged cation and a large, polarizable anion. Li⁺ is a smaller cation than K⁺, and I⁻ is a larger and more polarizable anion than F⁻. Therefore, LiI has the most covalent character among the options."
    },
    {
        "question": "A larger ionic charge on the cation will lead to a **____________** lattice enthalpy.",
        "options": ["less exothermic", "more exothermic", "less endothermic", "more endothermic"],
        "answer": "more exothermic",
        "explanation": "A larger ionic charge leads to a stronger electrostatic attraction between the ions, releasing more energy when the lattice is formed. This results in a more exothermic (more negative) lattice enthalpy."
    },
    {
        "question": "Which of the following would be expected to have the most exothermic lattice enthalpy?",
        "options": ["NaF", "MgO", "LiF", "NaCl"],
        "answer": "MgO",
        "explanation": "Lattice enthalpy is determined primarily by ionic charge and size. While LiF has smaller ions than NaF, MgO has much higher ionic charges (+2 and -2) compared to the others (+1 and -1). The effect of charge is greater than the effect of size, making MgO's lattice enthalpy significantly more exothermic."
    },
]

# Initialize session state for the app
if 'current_compound' not in st.session_state:
    st.session_state.current_compound = "NaCl"
if 'step_index' not in st.session_state:
    st.session_state.step_index = 0
if 'show_all' not in st.session_state:
    st.session_state.show_all = False
if 'quiz_answer' not in st.session_state:
    st.session_state.quiz_answer = None

def next_step():
    """Increments the step index."""
    if st.session_state.step_index < len(BORN_HABER_DATA[st.session_state.current_compound]["steps"]) - 1:
        st.session_state.step_index += 1

def previous_step():
    """Decrements the step index."""
    if st.session_state.step_index > 0:
        st.session_state.step_index -= 1

def show_all_steps():
    """Sets the show_all flag to True."""
    st.session_state.show_all = True
    st.session_state.step_index = 0

def hide_all_steps():
    """Sets the show_all flag to False and resets the step index."""
    st.session_state.show_all = False
    st.session_state.step_index = 0

def select_compound():
    """Handles the change of compound, resetting the view."""
    hide_all_steps()

# --- Streamlit UI Layout ---

st.set_page_config(
    page_title="Born-Haber Cycle & Concepts",
    page_icon="⚛️",
    layout="wide",
)

st.title("⚛️ Born-Haber Cycle & Conceptual Questions")

# Create tabs for different sections
tab1, tab2 = st.tabs(["Born-Haber Cycle Diagram", "Conceptual Questions"])

with tab1:
    st.header("Born-Haber Cycle Interactive Diagram")
    st.write("This tool visualizes the energy changes involved in forming an ionic compound from its constituent elements.")

    # Sidebar for controls
    st.sidebar.header("Diagram Controls")
    compound_options = list(BORN_HABER_DATA.keys())
    selected_compound = st.sidebar.selectbox("Select a Compound:", compound_options, index=compound_options.index(st.session_state.current_compound), on_change=select_compound, key="compound_select")
    st.session_state.current_compound = selected_compound

    current_data = BORN_HABER_DATA[st.session_state.current_compound]
    num_steps = len(current_data["steps"])

    # Navigation buttons
    col1, col2 = st.sidebar.columns(2)
    with col1:
        st.button("Previous", on_click=previous_step, disabled=st.session_state.step_index == 0 or st.session_state.show_all)
    with col2:
        st.button("Next", on_click=next_step, disabled=st.session_state.step_index == num_steps - 1 or st.session_state.show_all)
    
    if st.session_state.show_all:
        st.sidebar.button("Show Step-by-Step", on_click=hide_all_steps)
    else:
        st.sidebar.button("Show Full Diagram", on_click=show_all_steps)

    st.markdown("---")
    st.subheader(current_data["title"])

    # Diagram and step details
    initial_species = current_data["overall_reaction"].split("→")[0].strip()
    final_species = current_data["overall_reaction"].split("→")[1].strip()

    # Calculate cumulative enthalpy values for each level
    levels = []
    cumulative_enthalpy = 0
    # Add initial state
    levels.append({"species": initial_species, "enthalpy": 0})
    for step in current_data["steps"]:
        cumulative_enthalpy += step["value"]
        levels.append({"species": step["species"], "enthalpy": cumulative_enthalpy})
    
    # Add final product state
    levels.append({"species": final_species, "enthalpy": current_data["enthalpy_formation"]})

    # Find min and max enthalpy to scale the diagram
    all_enthalpies = [l["enthalpy"] for l in levels]
    min_enthalpy = min(all_enthalpies)
    max_enthalpy = max(all_enthalpies)
    
    # Scaling factors for diagram
    diagram_height_px = 600
    enthalpy_range = max_enthalpy - min_enthalpy
    if enthalpy_range == 0:
        enthalpy_range = 1  # Avoid division by zero
    scale = diagram_height_px / enthalpy_range

    diagram_style = """
        .diagram-container {
            position: relative;
            width: 100%;
            height: 600px;
            font-family: 'Inter', sans-serif;
            border-left: 2px solid black;
            border-bottom: 2px solid black;
        }
        .level {
            position: absolute;
            left: 0;
            width: 100%;
            height: 2px;
            background-color: black;
            z-index: 1;
        }
        .species-label {
            position: absolute;
            left: -15px;
            font-size: 0.9em;
            transform: translateY(-50%);
            white-space: nowrap;
            text-align: right;
        }
        .enthalpy-label {
            position: absolute;
            font-size: 0.9em;
            white-space: nowrap;
            padding-left: 5px;
            transform: translateX(100%);
            z-index: 2;
        }
        .arrow {
            position: absolute;
            width: 2px;
            background-color: black;
            z-index: 2;
        }
        .arrow-head {
            width: 0;
            height: 0;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            position: absolute;
        }
    """
    st.markdown(f"<style>{diagram_style}</style>", unsafe_allow_html=True)
    
    diagram_html = f"<div class='diagram-container'>"

    # Map enthalpy values to pixel positions (y-axis)
    def get_y_position(enthalpy):
        return diagram_height_px - ((enthalpy - min_enthalpy) * scale)

    # Draw the overall reaction arrow
    initial_y = get_y_position(levels[0]['enthalpy'])
    final_y = get_y_position(levels[-1]['enthalpy'])
    overall_height = final_y - initial_y
    arrow_direction = 'down' if overall_height > 0 else 'up'
    arrow_top = initial_y
    if arrow_direction == 'up':
        overall_height = -overall_height
        arrow_top = final_y
    
    diagram_html += f"""
        <div style="
            position: absolute;
            left: 90%;
            top: {arrow_top}px;
            height: {overall_height}px;
            width: 2px;
            background-color: black;
        ">
            <div style="
                position: absolute;
                bottom: {'-5px' if arrow_direction == 'down' else 'auto'};
                top: {'auto' if arrow_direction == 'down' else '-5px'};
                width: 0;
                height: 0;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid black;
                border-bottom: {'auto' if arrow_direction == 'down' else '5px solid black'};
                transform: translateX(-50%);
            "></div>
        </div>
        <div style="
            position: absolute;
            left: 90%;
            top: {initial_y + (final_y-initial_y)/2}px;
            transform: translateX(10px) translateY(-50%);
            font-size: 0.9em;
            white-space: nowrap;
        ">
            $$ \Delta H_f = {current_data['enthalpy_formation']} \\text{{ kJ/mol}} $$
        </div>
    """

    # Draw individual steps
    for i, step in enumerate(current_data["steps"]):
        start_y = get_y_position(levels[i]['enthalpy'])
        end_y = get_y_position(levels[i+1]['enthalpy'])
        
        arrow_height = end_y - start_y
        arrow_direction = 'down' if arrow_height > 0 else 'up'
        arrow_top = start_y
        if arrow_direction == 'up':
            arrow_height = -arrow_height
            arrow_top = end_y
        
        is_active = (i == st.session_state.step_index and not st.session_state.show_all) or st.session_state.show_all
        color = '#4CAF50' if is_active else 'black'

        # Draw the enthalpy value label
        diagram_html += f"""
            <div style="
                position: absolute;
                left: 50%;
                top: {start_y + (end_y - start_y)/2}px;
                transform: translateX(10px) translateY(-50%);
                color: {color};
            ">
                $$ {step['symbol']} = {step['value']} \\text{{ kJ/mol}} $$
            </div>
        """

        # Draw the arrow for the step
        diagram_html += f"""
            <div style="
                position: absolute;
                left: 50%;
                top: {arrow_top}px;
                height: {arrow_height}px;
                width: 2px;
                background-color: {color};
            ">
                <div style="
                    position: absolute;
                    bottom: {'-5px' if arrow_direction == 'down' else 'auto'};
                    top: {'auto' if arrow_direction == 'down' else '-5px'};
                    width: 0;
                    height: 0;
                    border-left: 5px solid transparent;
                    border-right: 5px solid transparent;
                    border-top: 5px solid {color};
                    border-bottom: {'auto' if arrow_direction == 'down' else '5px solid {color}'};
                    transform: translateX(-50%);
                "></div>
            </div>
        """

    # Draw the levels and species labels
    for level in levels:
        y_pos = get_y_position(level['enthalpy'])
        is_active = False
        if st.session_state.show_all:
            is_active = True
        else:
            current_step_species = current_data['steps'][st.session_state.step_index]['species']
            if level['species'] == current_step_species or (st.session_state.step_index == 0 and level['enthalpy'] == 0):
                is_active = True
        
        level_style = f"top: {y_pos}px; width: 40%; left: 0;"
        label_style = f"top: {y_pos}px; right: 55%;"
        diagram_html += f"<div class='level' style='{level_style}'></div>"
        diagram_html += f"<div class='species-label {'active-step' if is_active else ''}' style='{label_style}'>$$ {level['species']} $$</div>"

    diagram_html += "</div>"
    st.markdown(diagram_html, unsafe_allow_html=True)

    # Hess's Law Verification
    st.markdown("---")
    st.subheader("Hess's Law Verification")
    st.write("""
    According to Hess's Law, the sum of the enthalpy changes for the individual steps
    of the Born-Haber cycle should equal the standard enthalpy of formation.
    """)

    steps_table = pd.DataFrame(current_data["steps"])
    steps_table = steps_table.drop("species", axis=1)
    steps_table.rename(columns={"name": "Process", "symbol": "Symbol", "equation": "Equation", "value": "Value (kJ/mol)"}, inplace=True)
    st.dataframe(steps_table)

    total_sum_calc = sum([step["value"] for step in current_data["steps"]])
    st.markdown(f"**Sum of all steps:** `{total_sum_calc} kJ/mol`")
    st.markdown(f"**Standard Enthalpy of Formation, $\\Delta H_{{f}}$:** `{current_data['enthalpy_formation']} kJ/mol`")

    if total_sum_calc == current_data['enthalpy_formation']:
        st.success("✅ The values match! This verifies Hess's Law for this compound.")
    else:
        st.warning("⚠️ The values are close but do not match exactly. This is common due to experimental variations and rounding of data.")

with tab2:
    st.header("Conceptual Questions")
    st.write("Test your understanding of the factors that affect lattice enthalpy and covalent character.")

    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'submitted' not in st.session_state:
        st.session_state.submitted = False

    def check_answer(selected_option, correct_answer):
        st.session_state.submitted = True
        st.session_state.quiz_answer = selected_option
        st.session_state.quiz_correct = (selected_option == correct_answer)

    def next_question():
        st.session_state.current_question = (st.session_state.current_question + 1) % len(CONCEPTUAL_QUESTIONS)
        st.session_state.submitted = False
        st.session_state.quiz_answer = None
        st.session_state.quiz_correct = False

    def previous_question():
        st.session_state.current_question = (st.session_state.current_question - 1 + len(CONCEPTUAL_QUESTIONS)) % len(CONCEPTUAL_QUESTIONS)
        st.session_state.submitted = False
        st.session_state.quiz_answer = None
        st.session_state.quiz_correct = False

    question_data = CONCEPTUAL_QUESTIONS[st.session_state.current_question]
    st.markdown(f"**Question {st.session_state.current_question + 1} of {len(CONCEPTUAL_QUESTIONS)}**")
    st.markdown(f"### {question_data['question']}")

    selected_option = st.radio("Choose the best answer:", question_data['options'], key="quiz_radio", disabled=st.session_state.submitted)

    col1, col2 = st.columns(2)
    with col1:
        st.button("Check Answer", on_click=check_answer, args=(selected_option, question_data['answer']), disabled=st.session_state.submitted)
    with col2:
        st.button("Next Question", on_click=next_question)
    
    st.button("Previous Question", on_click=previous_question)

    if st.session_state.submitted:
        if st.session_state.quiz_correct:
            st.success("✅ Correct!")
        else:
            st.error("❌ Incorrect, try again.")
        
        st.markdown("---")
        st.markdown("#### Explanation:")
        st.markdown(question_data["explanation"])