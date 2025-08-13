import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date
import sys
import os

# Add the value_calculator_v2 directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'value_calculator_v2'))

from templates.business_objectives import BusinessObjectives
from templates.kpi_templates import KPITemplates
from templates.ccaas_kpis import CCaaSKPIs
from utils.financial_calculations import FinancialCalculator
from utils.data_export import DataExporter
from utils.powerpoint_export import PowerPointExporter

# Page Configuration
st.set_page_config(
    page_title="CCaaS ROI Calculator",
    page_icon="📞",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'project_data' not in st.session_state:
    st.session_state.project_data = {}
if 'business_objectives' not in st.session_state:
    st.session_state.business_objectives = []
if 'kpis' not in st.session_state:
    st.session_state.kpis = []
if 'costs' not in st.session_state:
    st.session_state.costs = []
if 'benefits' not in st.session_state:
    st.session_state.benefits = []
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0

def welcome_step():
    st.header("📞 CCaaS ROI Calculator")
    st.markdown("### Your Complete Contact Center as a Service ROI Calculator")
    
    # Introduction
    st.markdown("""
    This comprehensive tool transforms complex Excel-based value assessment processes into an intuitive, 
    guided workflow specifically designed for Contact Center as a Service (CCaaS) implementations. 
    Get industry-specific insights, KPIs, and financial modeling tailored for CCaaS business cases.
    """)
    
    # Key Features
    st.subheader("🚀 Key Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📊 Multi-Objective Analysis**
        - Support for multiple business objectives simultaneously
        - 18+ pre-configured KPIs across all value drivers
        - Dynamic KPI selection based on your objectives
        
        **💰 Advanced Financial Modeling**
        - NPV, ROI, IRR, and Payback Period calculations
        - Multiple cost calculation methods
        - Growth rates and escalation support
        
        **🎯 CCaaS-Specific Templates**
        - 33+ Contact Center KPIs across 7 categories
        - Industry-specific business objectives
        - CCaaS implementation cost models

        """)
    
    with col2:
        st.markdown("""
        **📈 Interactive Visualizations**
        - Cash flow analysis charts
        - Investment decision guidance
        - Risk assessment metrics
        
        **📋 Professional Reporting**
        - Multi-sheet Excel export
        - Complete analysis documentation
        - Shareable business case reports
        
        **🔄 Flexible Workflow**
        - ROM or Detailed Business Value analysis
        - Step-by-step guided process
        - Save and resume capabilities
        """)
    
    # Workflow Overview
    st.subheader("📋 7-Step Workflow Overview")
    
    workflow_steps = [
        {
            "step": "1. Project Setup",
            "icon": "⚙️",
            "description": "Define CCaaS project parameters, duration, discount rate, and business case type (ROM or Detailed).",
            "time": "2-3 minutes"
        },
        {
            "step": "2. Business Objectives", 
            "icon": "🎯",
            "description": "Select from Cost Optimization, Revenue Uplift, or Customer Experience objectives with specific value drivers.",
            "time": "5-10 minutes"
        },
        {
            "step": "3. KPIs Definition",
            "icon": "📊",
            "description": "Choose from 33+ CCaaS-specific KPIs automatically filtered based on your business objectives.",
            "time": "10-15 minutes"
        },
        {
            "step": "4. Cost Analysis",
            "icon": "💸",
            "description": "Define implementation and operational costs using multiple calculation methods with growth rates.",
            "time": "15-20 minutes"
        },
        {
            "step": "5. Benefit Analysis",
            "icon": "📈",
            "description": "Specify expected benefits with confidence levels, start years, and annual growth rates.",
            "time": "15-20 minutes"
        },
        {
            "step": "6. ROI Calculation",
            "icon": "🧮",
            "description": "Review comprehensive financial analysis with NPV, ROI, IRR, and investment decision guidance.",
            "time": "5-10 minutes"
        },
        {
            "step": "7. Results & Export",
            "icon": "📄",
            "description": "Generate professional Excel reports with complete analysis and shareable business case.",
            "time": "2-5 minutes"
        }
    ]
    
    for i, step_info in enumerate(workflow_steps):
        with st.expander(f"{step_info['icon']} {step_info['step']} - {step_info['time']}", expanded=False):
            st.write(step_info["description"])
            
            # Special notes for specific steps
            if i == 1:  # Business Objectives
                st.info("💡 **Multi-Objective Support**: You can select multiple business objectives to see all relevant KPIs combined in the next step.")
            elif i == 2:  # KPIs Definition  
                st.info("📊 **Smart KPI Filtering**: KPIs are automatically filtered based on ALL business objectives you selected in Step 2.")
            elif i == 3:  # Cost Analysis
                st.info("💰 **Flexible Costing**: Supports Fixed Amount, Per Unit, Per User License, Per Hour Rate, and Percentage-based calculations.")
    
    # Business Case Types
    st.subheader("📋 Business Case Types")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🔍 ROM Business Value**
        - Quick assessment for initial decisions
        - Limited to 3 KPIs maximum
        - Faster completion time (30-45 minutes)
        - Ideal for preliminary evaluation
        """)
    
    with col2:
        st.markdown("""
        **📊 Detailed Business Value**
        - Comprehensive analysis for final decisions
        - Unlimited KPIs
        - Complete feature set (60-90 minutes)
        - Professional business case documentation
        """)
    
    
    
    # Call to Action
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🚀 Start Your ROI Analysis", type="primary", use_container_width=True):
            st.session_state.current_step = 1
            st.success("✅ Let's begin with Project Setup!")
            st.rerun()

def main():
    # Apply very light orange background
    st.markdown("""
    <style>
    .stApp {
        background-color: #FFF8F0;
    }
    .stMarkdown {
        background-color: transparent;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("📞 CCaaS ROI Calculator")
    st.markdown("*Comprehensive ROI Calculator for Contact Center as a Service Projects*")
    
    # Visual Workflow Overview at the top
    st.subheader("📋 7-Step Workflow Overview")
    
    # Create workflow visualization with arrows
    workflow_steps = [
        {"step": "1", "title": "Project Setup", "icon": "⚙️"},
        {"step": "2", "title": "Business Objectives", "icon": "🎯"},
        {"step": "3", "title": "KPIs Definition", "icon": "📊"},
        {"step": "4", "title": "Cost Analysis", "icon": "💸"},
        {"step": "5", "title": "Benefit Analysis", "icon": "📈"},
        {"step": "6", "title": "ROI Calculation", "icon": "🧮"},
        {"step": "7", "title": "Results & Export", "icon": "📄"}
    ]
    
    # Create workflow using Streamlit columns for better compatibility
    current_step = st.session_state.current_step
    
    # Create container with background
    st.markdown("""
    <style>
    .workflow-container {
        background: linear-gradient(135deg, #FAFAFA, #F0F0F0);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
    }
    </style>
    <div class="workflow-container">
    """, unsafe_allow_html=True)
    
    # Create columns for workflow steps with arrows
    workflow_cols = []
    for i in range(len(workflow_steps)):
        workflow_cols.append(2)  # Step column
        if i < len(workflow_steps) - 1:  # Add arrow column except for last step
            workflow_cols.append(1)  # Arrow column
    
    cols = st.columns(workflow_cols)
    
    col_index = 0
    for i, step_info in enumerate(workflow_steps):
        with cols[col_index]:
            # Determine step status and styling
            step_num = int(step_info["step"])
            
            if step_num == current_step:
                # Current step - blue highlight
                bg_color = "#E3F2FD"
                border_color = "#2196F3"
                text_color = "#1976D2"
                icon_display = step_info['icon']
                shadow = "0 4px 12px rgba(33, 150, 243, 0.3)"
            elif step_num < current_step:
                # Completed step - green
                bg_color = "#E8F5E8"
                border_color = "#4CAF50"
                text_color = "#388E3C"
                icon_display = "✅"
                shadow = "0 4px 12px rgba(76, 175, 80, 0.3)"
            else:
                # Future step - gray
                bg_color = "#F5F5F5"
                border_color = "#BDBDBD"
                text_color = "#757575"
                icon_display = step_info['icon']
                shadow = "0 2px 8px rgba(189, 189, 189, 0.2)"
            
            # Display step box
            st.markdown(f"""
            <div style="
                background-color: {bg_color};
                border: 3px solid {border_color};
                border-radius: 12px;
                padding: 15px 10px;
                text-align: center;
                height: 100px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                box-shadow: {shadow};
                color: {text_color};
            ">
                <div style="font-size: 28px; margin-bottom: 5px;">{icon_display}</div>
                <div style="font-weight: bold; font-size: 14px; margin-bottom: 3px;">{step_info['step']}</div>
                <div style="font-size: 11px; line-height: 1.2; font-weight: 500;">{step_info['title']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        col_index += 1
        
        # Add arrow between steps
        if i < len(workflow_steps) - 1:
            with cols[col_index]:
                # Determine arrow color based on progress
                if step_num < current_step:
                    arrow_color = "#4CAF50"  # Green for completed connections
                elif step_num == current_step:
                    arrow_color = "#2196F3"  # Blue for current connection
                else:
                    arrow_color = "#BDBDBD"  # Gray for future connections
                
                st.markdown(f"""
                <div style="
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    height: 100px;
                    font-size: 24px;
                    color: {arrow_color};
                ">
                    →
                </div>
                """, unsafe_allow_html=True)
            col_index += 1
    
    # Close container
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Show progress indicator only when not on Welcome page
    if st.session_state.current_step > 0:
        # Progress Indicator
        progress_cols = st.columns(7)
        steps = [
            "Project Setup", 
            "Business Objectives", 
            "KPIs Definition", 
            "Cost Analysis", 
            "Benefit Analysis", 
            "ROI Calculation", 
            "Results & Export"
        ]
        
        for i, (col, step) in enumerate(zip(progress_cols, steps), 1):
            with col:
                if i == st.session_state.current_step:
                    st.markdown(f"**🔵 {i}. {step}**")
                elif i < st.session_state.current_step:
                    st.markdown(f"✅ {i}. {step}")
                else:
                    st.markdown(f"⚪ {i}. {step}")
        
        st.markdown("---")
        
        # Navigation
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            if st.button("← Previous", disabled=st.session_state.current_step <= 0):
                st.session_state.current_step -= 1
                st.rerun()
        
        with col3:
            max_step = 7
            if st.button("Next →", disabled=st.session_state.current_step >= max_step):
                st.session_state.current_step += 1
                st.rerun()
    
    # Step-based Navigation
    if st.session_state.current_step == 0:
        welcome_step()
    elif st.session_state.current_step == 1:
        project_setup_step()
    elif st.session_state.current_step == 2:
        business_objectives_step()
    elif st.session_state.current_step == 3:
        kpis_definition_step()
    elif st.session_state.current_step == 4:
        cost_analysis_step()
    elif st.session_state.current_step == 5:
        benefit_analysis_step()
    elif st.session_state.current_step == 6:
        roi_calculation_step()
    elif st.session_state.current_step == 7:
        results_export_step()

def project_setup_step():
    st.header("1. Project Setup")
    
    with st.form("project_setup"):
        col1, col2 = st.columns(2)
        
        with col1:
            project_name = st.text_input(
                "Project Name*", 
                value=st.session_state.project_data.get('project_name', ''),
                placeholder="e.g., CCaaS Implementation"
            )
            
            # Set project type to CCaaS automatically
            project_type = "CCaaS"
            st.markdown("**Project Type:** Contact Center as a Service (CCaaS)")
            
            business_case_type = st.selectbox(
                "Business Case Type*",
                options=["Choose One", "ROM Business Value", "Detailed Business Value"],
                index=0 if st.session_state.project_data.get('business_case_type') == '' else
                      ["Choose One", "ROM Business Value", "Detailed Business Value"].index(st.session_state.project_data.get('business_case_type', 'Choose One'))
            )
            
            industry = st.selectbox(
                "Client Industry*",
                options=["Choose One", "Financial Services", "Retail", "CPG", "Other"],
                index=0 if st.session_state.project_data.get('industry') == '' else
                      ["Choose One", "Financial Services", "Retail", "CPG", "Other"].index(st.session_state.project_data.get('industry', 'Choose One')),
                help="Select the client's industry sector"
            )
        
        with col2:
            project_duration = st.number_input(
                "Project Duration (years)*", 
                min_value=1, 
                max_value=10, 
                value=st.session_state.project_data.get('project_duration', 3)
            )
            
            discount_rate = st.number_input(
                "Discount Rate (%)*", 
                min_value=0.0, 
                max_value=20.0, 
                value=st.session_state.project_data.get('discount_rate', 10.0),
                step=0.5
            )
            
            currency = st.selectbox(
                "Currency*",
                options=["USD", "EUR", "GBP", "CAD", "AUD"],
                index=["USD", "EUR", "GBP", "CAD", "AUD"].index(st.session_state.project_data.get('currency', 'USD'))
            )
        
        project_description = st.text_area(
            "Project Description",
            value=st.session_state.project_data.get('project_description', ''),
            placeholder="Brief description of the project objectives and scope..."
        )
        
        submitted = st.form_submit_button("Save Project Setup")
        
        if submitted:
            if project_name and business_case_type != "Choose One" and industry != "Choose One":
                st.session_state.project_data.update({
                    'project_name': project_name,
                    'project_type': project_type,  # Always "CCaaS"
                    'business_case_type': business_case_type,
                    'industry': industry,
                    'project_duration': project_duration,
                    'discount_rate': discount_rate,
                    'currency': currency,
                    'project_description': project_description
                })
                st.success("✅ CCaaS project setup saved successfully!")
            else:
                st.error("⚠️ Please fill in all required fields marked with *")
    
    # Display current project info
    if st.session_state.project_data:
        st.subheader("Current Project Configuration")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Project Name", st.session_state.project_data.get('project_name', 'Not set'))
            st.metric("Project Type", "CCaaS")
        
        with col2:
            st.metric("Business Case Type", st.session_state.project_data.get('business_case_type', 'Not set'))
            st.metric("Client Industry", st.session_state.project_data.get('industry', 'Not set'))
        
        with col3:
            st.metric("Duration", f"{st.session_state.project_data.get('project_duration', 0)} years")
            st.metric("Discount Rate", f"{st.session_state.project_data.get('discount_rate', 0)}%")
        
        with col4:
            st.metric("Currency", st.session_state.project_data.get('currency', 'Not set'))

def business_objectives_step():
    st.header("2. Business Objectives")
    st.markdown("Define your business objectives and their corresponding value drivers.")
    
    # Business Objective Selection (outside of form for dynamic updates)
    col1, col2 = st.columns(2)
    
    with col1:
        business_objective = st.selectbox(
            "Select Business Objective*",
            options=["Choose One", "Cost Optimization", "Revenue Uplift", "Customer/User Experience"],
            key="business_objective_select"
        )
    
    with col2:
        # Dynamic Value Driver based on Business Objective
        if business_objective == "Cost Optimization":
            value_driver_options = [
                "Choose One",
                "Reduce Labor Cost (Agent Efficiency Productivity)",
                "Increase Operational Efficiency (Reduce Cost-to-Serve)",
                "Reduce Fixed Cost (Overhead / Technology Spend)"
            ]
        elif business_objective == "Revenue Uplift":
            value_driver_options = [
                "Choose One",
                "Increase Customer Value (Revenue Expansion)"
            ]
        elif business_objective == "Customer/User Experience":
            value_driver_options = [
                "Choose One",
                "Increase CX Effectiveness (Satisfaction, Loyalty)"
            ]
        else:
            value_driver_options = ["Choose One"]
        
        value_driver = st.selectbox(
            "Value Driver*",
            options=value_driver_options,
            key="value_driver_select"
        )
    
    # Objective Form
    with st.form("business_objective_form"):
        st.subheader("Add Business Objective")
        
        col1, col2 = st.columns(2)
        
        with col1:
            priority = st.selectbox(
                "Priority",
                options=["Not Specified", "High", "Medium", "Low"]
            )
        
        with col2:
            success_criteria = st.text_input(
                "Success Criteria",
                placeholder="e.g., Reduce operational costs by 15%"
            )
        
        description = st.text_area(
            "Description",
            placeholder="Detailed description of the business objective..."
        )
        
        submitted = st.form_submit_button("Add Objective")
        
        if submitted:
            if business_objective != "Choose One" and value_driver != "Choose One":
                
                new_objective = {
                    'business_objective': business_objective,
                    'value_driver': value_driver,
                    'priority': priority if priority != "Not Specified" else "",
                    'success_criteria': success_criteria,
                    'description': description
                }
                st.session_state.business_objectives.append(new_objective)
                st.success("✅ Business objective added successfully!")
                st.rerun()
            else:
                st.error("⚠️ Please select both Business Objective and Value Driver")
    
    # Display current objectives
    if st.session_state.business_objectives:
        st.subheader("Current Business Objectives")
        for i, obj in enumerate(st.session_state.business_objectives):
            with st.expander(f"Objective {i+1}: {obj['value_driver']}", expanded=False):
                st.write(f"**Business Objective:** {obj['business_objective']}")
                st.write(f"**Value Driver:** {obj['value_driver']}")
                if obj['priority']:
                    st.write(f"**Priority:** {obj['priority']}")
                if obj['description']:
                    st.write(f"**Description:** {obj['description']}")
                if obj['success_criteria']:
                    st.write(f"**Success Criteria:** {obj['success_criteria']}")
                if st.button(f"Remove", key=f"remove_obj_{i}"):
                    st.session_state.business_objectives.pop(i)
                    st.rerun()
        
        st.success(f"✅ {len(st.session_state.business_objectives)} objectives defined! You can proceed to the next step.")
    else:
        st.warning("⚠️ Please add at least one business objective to proceed.")

def kpis_definition_step():
    st.header("3. KPIs Definition")
    
    # Check business case type for KPI limits
    business_case_type = st.session_state.project_data.get('business_case_type', 'ROM Business Value')
    current_kpi_count = len(st.session_state.kpis)
    
    if business_case_type == "ROM Business Value":
        st.markdown("Define Key Performance Indicators to measure project success. **ROM Business Value is limited to 3 KPIs maximum.**")
        if current_kpi_count >= 3:
            st.info("📊 **KPI Limit Reached**: ROM Business Value allows maximum 3 KPIs. You have reached the limit.")
    else:
        st.markdown("Define Key Performance Indicators to measure project success.")
    
    # KPI Source Selection
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Check which Value Drivers were selected in Business Objectives
        selected_value_drivers = set()
        
        for obj in st.session_state.business_objectives:
            value_driver = obj.get('value_driver')
            if value_driver:
                selected_value_drivers.add(value_driver)
        
        # Determine which KPI sets to show based on selected value drivers
        has_labor_cost_objective = "Reduce Labor Cost (Agent Efficiency Productivity)" in selected_value_drivers
        has_operational_efficiency_objective = "Increase Operational Efficiency (Reduce Cost-to-Serve)" in selected_value_drivers
        has_fixed_cost_objective = "Reduce Fixed Cost (Overhead / Technology Spend)" in selected_value_drivers
        has_customer_value_objective = "Increase Customer Value (Revenue Expansion)" in selected_value_drivers
        has_cx_effectiveness_objective = "Increase CX Effectiveness (Satisfaction, Loyalty)" in selected_value_drivers
        
        # Build combined KPI options based on ALL selected value drivers
        specific_kpis = ["Choose One"]
        
        if has_labor_cost_objective:
            specific_kpis.extend([
                "AHT (Average Handling Time)",
                "% Calls Deflected (Automation, Decreased Cost per Interaction)",
                "Agent Occupancy",
                "Aftercall Work",
                "Average Queue Time",
                "New Employee Training Days"
            ])
        
        if has_operational_efficiency_objective:
            specific_kpis.extend([
                "FCR (First Call Resolution)",
                "Self-service Expansion",
                "% Agent Disputes",
                "% Escalations",
                "Supervisor-to-Staff Ratio"
            ])
        
        if has_fixed_cost_objective:
            specific_kpis.extend([
                "Overhead Cost",
                "Reduce Technology Spend"
            ])
        
        if has_customer_value_objective:
            specific_kpis.extend([
                "Revenue per Customer",
                "Customer Lifetime Value (CLV)",
                "Average Revenue per User (ARPU)",
                "Upsell/Cross-sell Rate",
                "Customer Acquisition Rate"
            ])
        
        if has_cx_effectiveness_objective:
            specific_kpis.extend([
                "Customer Satisfaction (CSAT)",
                "Net Promoter Score (NPS)",
                "Customer Effort Score (CES)",
                "Customer Retention Rate",
                "Customer Churn Rate"
            ])
        
        # Add general options
        specific_kpis.extend(["Other CCaaS KPIs", "General KPI Templates", "Custom"])
        
        # Show combined KPI options if any objectives are selected, otherwise show default
        if len(selected_value_drivers) > 0:
            kpi_source = st.selectbox(
                "KPI Source (based on your Business Objectives)",
                options=specific_kpis
            )
        else:
            # Default KPI source options when no objectives are defined
            kpi_source = st.selectbox(
                "KPI Source",
                options=["Choose One", "CCaaS Industry KPIs", "General KPI Templates", "Custom"]
            )
        
        # Handle specific Value Driver KPIs
        labor_cost_kpis = ["AHT (Average Handling Time)", "% Calls Deflected (Automation, Decreased Cost per Interaction)", 
                          "Agent Occupancy", "Aftercall Work", "Average Queue Time", "New Employee Training Days"]
        operational_efficiency_kpis = ["FCR (First Call Resolution)", "Self-service Expansion", "% Agent Disputes", 
                                      "% Escalations", "Supervisor-to-Staff Ratio"]
        fixed_cost_kpis = ["Overhead Cost", "Reduce Technology Spend"]
        customer_value_kpis = ["Revenue per Customer", "Customer Lifetime Value (CLV)", "Average Revenue per User (ARPU)",
                              "Upsell/Cross-sell Rate", "Customer Acquisition Rate"]
        cx_effectiveness_kpis = ["Customer Satisfaction (CSAT)", "Net Promoter Score (NPS)", "Customer Effort Score (CES)",
                                "Customer Retention Rate", "Customer Churn Rate"]
        
        if (kpi_source in labor_cost_kpis or kpi_source in operational_efficiency_kpis or 
            kpi_source in fixed_cost_kpis or kpi_source in customer_value_kpis or 
            kpi_source in cx_effectiveness_kpis):
            selected_kpi = kpi_source
            kpi_category = None
        elif kpi_source == "Other CCaaS KPIs" or kpi_source == "CCaaS Industry KPIs":
            kpi_category = st.selectbox(
                "CCaaS KPI Category",
                options=["Choose One"] + list(CCaaSKPIs.templates.keys())
            )
            
            if kpi_category and kpi_category != "Choose One":
                kpi_options = CCaaSKPIs.templates[kpi_category]
                selected_kpi = st.selectbox(
                    "Select CCaaS KPI",
                    options=["Choose One", "Custom"] + list(kpi_options.keys())
                )
            else:
                selected_kpi = "Custom"
        elif kpi_source == "General KPI Templates":
            kpi_category = st.selectbox(
                "General KPI Category",
                options=["Choose One"] + list(KPITemplates.templates.keys())
            )
            
            if kpi_category and kpi_category != "Choose One":
                kpi_options = KPITemplates.templates[kpi_category]
                selected_kpi = st.selectbox(
                    "Select General KPI",
                    options=["Choose One", "Custom"] + list(kpi_options.keys())
                )
            else:
                selected_kpi = "Custom"
        else:
            kpi_category = None
            selected_kpi = "Custom"
    
    with col2:
        st.markdown("**Current KPIs:**")
        for i, kpi in enumerate(st.session_state.kpis):
            st.write(f"{i+1}. {kpi['name']}")
    
    # KPI form - only show if not at ROM limit
    if business_case_type == "ROM Business Value" and current_kpi_count >= 3:
        st.subheader("KPI Limit Reached")
        st.warning("ROM Business Value is limited to 3 KPIs maximum. Please remove a KPI to add a new one, or switch to 'Detailed Business Value' in Project Setup for unlimited KPIs.")
    else:
        st.subheader("Add KPI")
        
        with st.form("kpi_form"):
            # Handle template data based on source
            template_data = None
            
            # Define specific Value Driver KPI templates
            value_driver_templates = {
                # Labor Cost KPIs
                "AHT (Average Handling Time)": {
                    "name": "AHT (Average Handling Time)",
                    "description": "Average time spent handling customer interactions",
                    "unit": "minutes",
                    "target_type": "Decrease"
                },
                "% Calls Deflected (Automation, Decreased Cost per Interaction)": {
                    "name": "% Calls Deflected (Automation, Decreased Cost per Interaction)",
                    "description": "Percentage of calls deflected through automation and self-service",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "Agent Occupancy": {
                    "name": "Agent Occupancy",
                    "description": "Percentage of time agents are actively handling customer interactions",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "Aftercall Work": {
                    "name": "Aftercall Work",
                    "description": "Time spent on post-call activities and documentation",
                    "unit": "minutes",
                    "target_type": "Decrease"
                },
                "Average Queue Time": {
                    "name": "Average Queue Time",
                    "description": "Average time customers wait in queue before being served",
                    "unit": "seconds",
                    "target_type": "Decrease"
                },
                "New Employee Training Days": {
                    "name": "New Employee Training Days",
                    "description": "Number of days required to train new employees to proficiency",
                    "unit": "days",
                    "target_type": "Decrease"
                },
                # Operational Efficiency KPIs
                "FCR (First Call Resolution)": {
                    "name": "FCR (First Call Resolution)",
                    "description": "Percentage of customer issues resolved on the first contact",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "Self-service Expansion": {
                    "name": "Self-service Expansion",
                    "description": "Growth in customer adoption of self-service options",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "% Agent Disputes": {
                    "name": "% Agent Disputes",
                    "description": "Percentage of agent decisions that result in customer disputes",
                    "unit": "%",
                    "target_type": "Decrease"
                },
                "% Escalations": {
                    "name": "% Escalations",
                    "description": "Percentage of customer interactions that require escalation to supervisors",
                    "unit": "%",
                    "target_type": "Decrease"
                },
                "Supervisor-to-Staff Ratio": {
                    "name": "Supervisor-to-Staff Ratio",
                    "description": "Ratio of supervisors to staff members in the contact center",
                    "unit": "ratio",
                    "target_type": "Decrease"
                },
                # Fixed Cost KPIs
                "Overhead Cost": {
                    "name": "Overhead Cost",
                    "description": "Total overhead costs including facilities, utilities, and administrative expenses",
                    "unit": "$",
                    "target_type": "Decrease"
                },
                "Reduce Technology Spend": {
                    "name": "Reduce Technology Spend",
                    "description": "Total technology-related expenses including software licenses, hardware, and maintenance",
                    "unit": "$",
                    "target_type": "Decrease"
                },
                # Customer Value KPIs (Revenue Uplift)
                "Revenue per Customer": {
                    "name": "Revenue per Customer",
                    "description": "Average revenue generated per customer over a specified period",
                    "unit": "$",
                    "target_type": "Increase"
                },
                "Customer Lifetime Value (CLV)": {
                    "name": "Customer Lifetime Value (CLV)",
                    "description": "Total revenue expected from a customer over their entire relationship",
                    "unit": "$",
                    "target_type": "Increase"
                },
                "Average Revenue per User (ARPU)": {
                    "name": "Average Revenue per User (ARPU)",
                    "description": "Average revenue generated per user, typically measured monthly or annually",
                    "unit": "$",
                    "target_type": "Increase"
                },
                "Upsell/Cross-sell Rate": {
                    "name": "Upsell/Cross-sell Rate",
                    "description": "Percentage of customers who purchase additional or upgraded services",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "Customer Acquisition Rate": {
                    "name": "Customer Acquisition Rate",
                    "description": "Rate at which new customers are acquired over a specified period",
                    "unit": "customers/month",
                    "target_type": "Increase"
                },
                # Customer Experience KPIs
                "Customer Satisfaction (CSAT)": {
                    "name": "Customer Satisfaction (CSAT)",
                    "description": "Measure of customer satisfaction with service interactions",
                    "unit": "score (1-5)",
                    "target_type": "Increase"
                },
                "Net Promoter Score (NPS)": {
                    "name": "Net Promoter Score (NPS)",
                    "description": "Customer loyalty metric measuring likelihood to recommend",
                    "unit": "score (-100 to 100)",
                    "target_type": "Increase"
                },
                "Customer Effort Score (CES)": {
                    "name": "Customer Effort Score (CES)",
                    "description": "Measure of how much effort customers put forth to get issues resolved",
                    "unit": "score (1-5)",
                    "target_type": "Decrease"
                },
                "Customer Retention Rate": {
                    "name": "Customer Retention Rate",
                    "description": "Percentage of customers retained over a specific period",
                    "unit": "%",
                    "target_type": "Increase"
                },
                "Customer Churn Rate": {
                    "name": "Customer Churn Rate",
                    "description": "Percentage of customers who stop using services over a specific period",
                    "unit": "%",
                    "target_type": "Decrease"
                }
            }
            
            if selected_kpi in value_driver_templates:
                template_data = value_driver_templates[selected_kpi]
            elif kpi_category and selected_kpi != "Custom" and selected_kpi != "Choose One":
                if kpi_source == "Other CCaaS KPIs" or kpi_source == "CCaaS Industry KPIs":
                    template_data = CCaaSKPIs.templates[kpi_category][selected_kpi]
                elif kpi_source == "General KPI Templates":
                    template_data = KPITemplates.templates[kpi_category][selected_kpi]
            
            col1, col2 = st.columns(2)
            
            with col1:
                if template_data:
                    kpi_name = st.text_input(
                        "KPI Name*", 
                        value=template_data.get('name', ''),
                        placeholder="e.g., Customer Satisfaction Score"
                    )
                    unit = st.text_input(
                        "Unit of Measurement*",
                        value=template_data.get('unit', ''),
                        placeholder="e.g., %, $, hours, score"
                    )
                else:
                    kpi_name = st.text_input(
                        "KPI Name*", 
                        placeholder="e.g., Customer Satisfaction Score"
                    )
                    unit = st.text_input(
                        "Unit of Measurement*",
                        placeholder="e.g., %, $, hours, score"
                    )
            
            with col2:
                if template_data:
                    target_type = st.selectbox(
                        "Target Type*",
                        options=["Choose One", "Increase", "Decrease"],
                        index=["Choose One", "Increase", "Decrease"].index(template_data.get('target_type', 'Choose One'))
                    )
                else:
                    target_type = st.selectbox(
                        "Target Type*",
                        options=["Choose One", "Increase", "Decrease"]
                    )
                
                baseline_value = st.number_input(
                    "Baseline Value*",
                    value=0.0,
                    help="Current value of this KPI"
                )
            
            if template_data:
                description = st.text_area(
                    "Description",
                    value=template_data.get('description', ''),
                    placeholder="Description of what this KPI measures..."
                )
            else:
                description = st.text_area(
                    "Description",
                    placeholder="Description of what this KPI measures..."
                )
            
            target_value = st.number_input(
                "Target Value*",
                value=0.0,
                help="Desired value of this KPI"
            )
            
            submitted = st.form_submit_button("Add KPI")
            
            if submitted:
                if kpi_name and unit and target_type != "Choose One":
                    new_kpi = {
                        'name': kpi_name,
                        'description': description,
                        'unit': unit,
                        'target_type': target_type,
                        'baseline_value': baseline_value,
                        'target_value': target_value,
                        'source': kpi_source,
                        'category': kpi_category if kpi_category else "Custom"
                    }
                    st.session_state.kpis.append(new_kpi)
                    st.success("✅ KPI added successfully!")
                    st.rerun()
                else:
                    st.error("⚠️ Please fill in all required fields marked with *")
    
    # Display current KPIs
    if st.session_state.kpis:
        st.subheader("Current KPIs")
        
        kpi_data = []
        for i, kpi in enumerate(st.session_state.kpis):
            kpi_data.append({
                'KPI': kpi['name'],
                'Unit': kpi['unit'],
                'Target': kpi['target_type'],
                'Baseline': f"{kpi['baseline_value']} {kpi['unit']}",
                'Target Value': f"{kpi['target_value']} {kpi['unit']}",
                'Source': kpi['source']
            })
        
        df_kpis = pd.DataFrame(kpi_data)
        st.dataframe(df_kpis, use_container_width=True)
        
        # Remove KPI buttons
        cols = st.columns(len(st.session_state.kpis))
        for i, col in enumerate(cols):
            with col:
                if st.button(f"Remove KPI {i+1}", key=f"remove_kpi_{i}"):
                    st.session_state.kpis.pop(i)
                    st.rerun()
        
        st.success(f"✅ {len(st.session_state.kpis)} KPIs defined!")
    else:
        st.warning("⚠️ Please add at least one KPI to proceed.")

def cost_analysis_step():
    st.header("4. Cost Analysis")
    st.markdown("Define all costs associated with the project implementation and operation.")
    
    # Cost form
    with st.form("cost_form"):
        st.subheader("Add Cost Item")
        
        col1, col2 = st.columns(2)
        
        with col1:
            cost_name = st.text_input(
                "Cost Name*",
                placeholder="e.g., Software License, Implementation Services"
            )
            
            cost_type = st.selectbox(
                "Cost Type*",
                options=["Choose One", "One-time", "Recurring"]
            )
            
            calculation_method = st.selectbox(
                "Calculation Method*",
                options=[
                    "Choose One",
                    "Fixed Amount",
                    "Per Unit Cost",
                    "Per User License",
                    "Per Hour Rate",
                    "Percentage Based"
                ]
            )
        
        with col2:
            # Always show Total Amount for Fixed Amount costs
            if cost_type == "One-time":
                total_amount = st.number_input("Total Amount ($)*", min_value=0.0, value=0.0, help="Total one-time cost for this item")
                
                if calculation_method == "Fixed Amount":
                    amount = total_amount
                    quantity = 1
                    unit_cost = amount
                elif calculation_method == "Per Unit Cost":
                    unit_cost = st.number_input("Cost per Unit ($)*", min_value=0.0, value=0.0)
                    quantity = st.number_input("Quantity*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Per User License":
                    unit_cost = st.number_input("Cost per User/License ($)*", min_value=0.0, value=0.0)
                    quantity = st.number_input("Number of Users/Licenses*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Per Hour Rate":
                    unit_cost = st.number_input("Hourly Rate ($)*", min_value=0.0, value=0.0)
                    quantity = st.number_input("Total Hours*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Percentage Based":
                    base_amount = st.number_input("Base Amount ($)*", min_value=0.0, value=0.0)
                    percentage = st.number_input("Percentage (%)*", min_value=0.0, value=0.0)
                    amount = base_amount * (percentage / 100)
                    unit_cost = amount
                    quantity = 1
                else:
                    amount = total_amount
                    unit_cost = total_amount
                    quantity = 1
            
            # Always show Per User Amount for Recurring costs
            elif cost_type == "Recurring":
                per_user_amount = st.number_input("Per User Amount ($)*", min_value=0.0, value=0.0, help="Annual cost per user for this recurring item")
                
                if calculation_method == "Fixed Amount":
                    amount = st.number_input("Annual Total Amount ($)*", min_value=0.0, value=0.0)
                    quantity = 1
                    unit_cost = amount
                elif calculation_method == "Per Unit Cost":
                    unit_cost = st.number_input("Cost per Unit ($)*", min_value=0.0, value=0.0)
                    quantity = st.number_input("Quantity*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Per User License":
                    unit_cost = per_user_amount
                    quantity = st.number_input("Number of Users/Licenses*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Per Hour Rate":
                    unit_cost = st.number_input("Hourly Rate ($)*", min_value=0.0, value=0.0)
                    quantity = st.number_input("Total Hours*", min_value=1, value=1)
                    amount = unit_cost * quantity
                elif calculation_method == "Percentage Based":
                    base_amount = st.number_input("Base Amount ($)*", min_value=0.0, value=0.0)
                    percentage = st.number_input("Percentage (%)*", min_value=0.0, value=0.0)
                    amount = base_amount * (percentage / 100)
                    unit_cost = amount
                    quantity = 1
                else:
                    amount = 0.0
                    unit_cost = per_user_amount
                    quantity = 1
            
            else:
                # Default case when no cost type is selected
                amount = 0.0
                unit_cost = 0.0
                quantity = 1
            
            # Show calculated total
            if cost_type != "Choose One" and calculation_method != "Choose One":
                if cost_type == "Recurring":
                    st.metric("Annual Calculated Total", f"${amount:,.2f}")
                else:
                    st.metric("Calculated Total", f"${amount:,.2f}")
        
        if cost_type == "Recurring":
            col1, col2 = st.columns(2)
            with col1:
                start_year = st.number_input(
                    "Start Year*",
                    min_value=1,
                    max_value=st.session_state.project_data.get('project_duration', 5),
                    value=1
                )
            with col2:
                annual_growth = st.number_input(
                    "Annual Growth/Escalation (%)",
                    min_value=0.0,
                    max_value=20.0,
                    value=0.0,
                    step=0.5,
                    help="Annual percentage increase in cost"
                )
        else:
            implementation_year = st.number_input(
                "Implementation Year*",
                min_value=1,
                max_value=st.session_state.project_data.get('project_duration', 5),
                value=1
            )
            start_year = implementation_year
            annual_growth = 0.0
        
        description = st.text_area(
            "Description",
            placeholder="Additional details about this cost..."
        )
        
        submitted = st.form_submit_button("Add Cost")
        
        if submitted:
            if cost_name and cost_type != "Choose One" and calculation_method != "Choose One" and amount > 0:
                new_cost = {
                    'name': cost_name,
                    'type': cost_type,
                    'calculation_method': calculation_method,
                    'unit_cost': unit_cost,
                    'quantity': quantity,
                    'amount': amount,
                    'start_year': start_year,
                    'annual_growth': annual_growth,
                    'description': description
                }
                st.session_state.costs.append(new_cost)
                st.success("✅ Cost item added successfully!")
                st.rerun()
            else:
                st.error("⚠️ Please fill in all required fields and ensure amount > 0")
    
    # Display current costs
    if st.session_state.costs:
        st.subheader("Current Cost Items")
        
        total_onetime = 0
        total_recurring_annual = 0
        
        for i, cost in enumerate(st.session_state.costs):
            with st.expander(f"Cost {i+1}: {cost['name']}", expanded=False):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Type:** {cost['type']}")
                    st.write(f"**Method:** {cost['calculation_method']}")
                
                with col2:
                    if cost['calculation_method'] != "Fixed Amount":
                        st.write(f"**Unit Cost:** ${cost['unit_cost']:,.2f}")
                        st.write(f"**Quantity:** {cost['quantity']}")
                    st.write(f"**Total Amount:** ${cost['amount']:,.2f}")
                
                with col3:
                    if cost['type'] == "Recurring":
                        st.write(f"**Start Year:** {cost['start_year']}")
                        if cost['annual_growth'] > 0:
                            st.write(f"**Annual Growth:** {cost['annual_growth']}%")
                    else:
                        st.write(f"**Implementation Year:** {cost['start_year']}")
                
                if cost['description']:
                    st.write(f"**Description:** {cost['description']}")
                
                if st.button(f"Remove Cost", key=f"remove_cost_{i}"):
                    st.session_state.costs.pop(i)
                    st.rerun()
            
            if cost['type'] == "One-time":
                total_onetime += cost['amount']
            else:
                total_recurring_annual += cost['amount']
        
        # Cost summary
        st.subheader("Cost Summary")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total One-time Costs", f"${total_onetime:,.2f}")
        with col2:
            st.metric("Total Annual Recurring Costs", f"${total_recurring_annual:,.2f}")
        with col3:
            project_duration = st.session_state.project_data.get('project_duration', 5)
            total_project_cost = total_onetime + (total_recurring_annual * project_duration)
            st.metric("Total Project Cost (Est.)", f"${total_project_cost:,.2f}")
        
        st.success(f"✅ {len(st.session_state.costs)} cost items defined!")
    else:
        st.warning("⚠️ Please add at least one cost item to proceed.")

def benefit_analysis_step():
    st.header("5. Benefit Analysis")
    st.markdown("Calculate financial benefits based on your defined KPIs and expected improvements.")
    
    # Check if KPIs are defined
    if not st.session_state.kpis:
        st.warning("⚠️ Please define KPIs in Step 3 before calculating benefits. KPIs will be automatically loaded here for benefit calculation.")
        return
    
    # KPI-Based Benefit Calculation Section
    st.subheader("📊 KPI-Based Benefit Calculations")
    st.markdown("*Each KPI from Step 3 is listed below. Enter your expected improvements to calculate financial benefits.*")
    
    # Auto-generate benefits from KPIs if not already done
    if len(st.session_state.benefits) == 0:
        for kpi in st.session_state.kpis:
            # Create a benefit entry for each KPI with pre-populated baseline and target values
            benefit_entry = {
                'name': f"Benefit from {kpi['name']}",
                'kpi_name': kpi['name'],
                'kpi_unit': kpi['unit'],
                'kpi_target_type': kpi['target_type'],
                'type': "KPI-Based",
                'annual_value': 0.0,
                'start_year': 1,
                'annual_growth': 0.0,
                'confidence_level': "Medium (70-89%)",
                'description': f"Financial benefit calculated from {kpi['name']} improvement",
                'is_kpi_based': True,
                'baseline_value': kpi.get('baseline_value', 0.0),  # Pre-populate from KPI definition
                'target_value': kpi.get('target_value', 0.0),      # Pre-populate from KPI definition
                'financial_impact_per_unit': 0.0
            }
            st.session_state.benefits.append(benefit_entry)
    
    # Update existing benefits with latest KPI values if they exist
    else:
        for benefit in st.session_state.benefits:
            if benefit.get('is_kpi_based', False):
                # Find matching KPI and update baseline/target values
                for kpi in st.session_state.kpis:
                    if kpi['name'] == benefit['kpi_name']:
                        # Only update if the benefit doesn't already have these values set by user
                        if benefit.get('baseline_value', 0.0) == 0.0:
                            benefit['baseline_value'] = kpi.get('baseline_value', 0.0)
                        if benefit.get('target_value', 0.0) == 0.0:
                            benefit['target_value'] = kpi.get('target_value', 0.0)
                        break
    
    # Display KPI-based benefit forms
    for i, benefit in enumerate(st.session_state.benefits):
        if benefit.get('is_kpi_based', False):
            kpi_name = benefit['kpi_name']
            kpi_unit = benefit['kpi_unit']
            target_type = benefit['kpi_target_type']
            
            with st.expander(f"📈 {kpi_name} ({kpi_unit})", expanded=True):
                st.markdown(f"**Target Type:** {target_type}")
                
                # Initialize variables
                baseline_value = 0.0
                target_value = 0.0
                improvement = 0.0
                financial_impact = 0.0
                annual_volume = 0
                annual_customer_volume = 0
                annual_benefit = 0.0
                
                # Find matching KPI to get pre-populated values
                matching_kpi = None
                for kpi in st.session_state.kpis:
                    if kpi['name'] == kpi_name:
                        matching_kpi = kpi
                        break
                
                # Get pre-populated values from KPI definition or benefit data
                kpi_baseline = matching_kpi.get('baseline_value', 0.0) if matching_kpi else 0.0
                kpi_target = matching_kpi.get('target_value', 0.0) if matching_kpi else 0.0
                
                # Use KPI values as defaults, but allow benefit-specific overrides
                default_baseline = benefit.get('baseline_value', kpi_baseline) if benefit.get('baseline_value', 0.0) != 0.0 else kpi_baseline
                default_target = benefit.get('target_value', kpi_target) if benefit.get('target_value', 0.0) != 0.0 else kpi_target
                
                # Special handling for Revenue per Customer
                if "Revenue per Customer" in kpi_name or "revenue per customer" in kpi_name.lower():
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        baseline_value = st.number_input(
                            f"Current Revenue per Customer ($)",
                            min_value=0.0,
                            value=default_baseline,
                            key=f"baseline_{i}",
                            help=f"Current revenue per customer (from KPI Definition: ${kpi_baseline})"
                        )
                    
                    with col2:
                        target_value = st.number_input(
                            f"Target Revenue per Customer ($)",
                            min_value=baseline_value,
                            value=max(default_target, baseline_value),
                            key=f"target_{i}",
                            help=f"Target improved revenue per customer (from KPI Definition: ${kpi_target})"
                        )
                        improvement = target_value - baseline_value if baseline_value > 0 else 0
                    
                    with col3:
                        annual_customer_volume = st.number_input(
                            f"Annual Volume of Customers",
                            min_value=0,
                            value=int(benefit.get('annual_customer_volume', 0)),
                            key=f"customer_volume_{i}",
                            help="Total number of customers per year"
                        )
                    
                    with col4:
                        st.metric("Revenue Increase per Customer", f"${improvement:.2f}")
                        if annual_customer_volume > 0:
                            st.metric("Total Annual Revenue Increase", f"${improvement * annual_customer_volume:,.2f}")
                    
                    # Calculate annual benefit: improvement × customer volume
                    annual_benefit = improvement * annual_customer_volume
                
                # Special handling for AHT (Average Handling Time)
                elif "AHT" in kpi_name or "Average Handling Time" in kpi_name:
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        baseline_value = st.number_input(
                            f"Current Baseline",
                            min_value=0.0,
                            value=default_baseline,
                            key=f"baseline_{i}",
                            help=f"Current {kpi_name} in {kpi_unit} (from KPI Definition: {kpi_baseline})"
                        )
                    
                    with col2:
                        if target_type == "Increase":
                            target_value = st.number_input(
                                f"Target Value",
                                min_value=baseline_value,
                                value=max(default_target, baseline_value),
                                key=f"target_{i}",
                                help=f"Target improved {kpi_name} (from KPI Definition: {kpi_target})"
                            )
                            improvement = target_value - baseline_value if baseline_value > 0 else 0
                        else:  # Decrease (typical for AHT)
                            target_value = st.number_input(
                                f"Target Value",
                                min_value=0.0,
                                max_value=baseline_value,
                                value=min(default_target, baseline_value) if default_target > 0 else baseline_value * 0.8,
                                key=f"target_{i}",
                                help=f"Target reduced {kpi_name} (from KPI Definition: {kpi_target})"
                            )
                            improvement = baseline_value - target_value if baseline_value > 0 else 0
                    
                    with col3:
                        annual_volume = st.number_input(
                            f"Annual Volume of Calls",
                            min_value=0,
                            value=int(benefit.get('annual_volume', 0)),
                            key=f"volume_{i}",
                            help="Total number of calls per year"
                        )
                    
                    with col4:
                        # For AHT, financial impact is typically cost per minute/hour saved
                        financial_impact = st.number_input(
                            f"Cost per {kpi_unit} ($)",
                            min_value=0.0,
                            value=benefit.get('financial_impact_per_unit', 0.0),
                            key=f"impact_{i}",
                            help=f"Cost per {kpi_unit} (e.g., agent cost per minute)"
                        )
                    
                    # Calculate annual benefit: improvement × volume × cost per unit
                    annual_benefit = improvement * annual_volume * financial_impact
                    annual_customer_volume = 0  # Not applicable for AHT KPIs
                    
                else:
                    # Standard calculation for other KPIs
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        baseline_value = st.number_input(
                            f"Current Baseline",
                            min_value=0.0,
                            value=default_baseline,
                            key=f"baseline_{i}",
                            help=f"Current value for {kpi_name} (from KPI Definition: {kpi_baseline})"
                        )
                    
                    with col2:
                        if target_type == "Increase":
                            target_value = st.number_input(
                                f"Target Value",
                                min_value=baseline_value,
                                value=max(default_target, baseline_value),
                                key=f"target_{i}",
                                help=f"Target improved value for {kpi_name} (from KPI Definition: {kpi_target})"
                            )
                            improvement = target_value - baseline_value if baseline_value > 0 else 0
                        else:  # Decrease
                            target_value = st.number_input(
                                f"Target Value",
                                min_value=0.0,
                                max_value=baseline_value,
                                value=min(default_target, baseline_value) if default_target > 0 else baseline_value * 0.8,
                                key=f"target_{i}",
                                help=f"Target reduced value for {kpi_name} (from KPI Definition: {kpi_target})"
                            )
                            improvement = baseline_value - target_value if baseline_value > 0 else 0
                    
                    with col3:
                        financial_impact = st.number_input(
                            f"$ Impact per Unit",
                            min_value=0.0,
                            value=benefit.get('financial_impact_per_unit', 0.0),
                            key=f"impact_{i}",
                            help=f"Financial impact per unit improvement in {kpi_name}"
                        )
                    
                    # Calculate annual benefit: improvement × financial impact
                    annual_benefit = improvement * financial_impact
                    annual_volume = 0  # Not applicable for non-AHT KPIs
                    annual_customer_volume = 0  # Not applicable for standard KPIs
                
                # Additional inputs row
                col4, col5, col6 = st.columns(3)
                
                with col4:
                    if "Revenue per Customer" in kpi_name or "revenue per customer" in kpi_name.lower():
                        # Metrics already shown in the Revenue per Customer section above
                        pass
                    elif "AHT" in kpi_name or "Average Handling Time" in kpi_name:
                        st.metric("Time Saved per Call", f"{improvement:.2f} {kpi_unit}")
                        if annual_volume > 0:
                            st.metric("Total Time Saved/Year", f"{improvement * annual_volume:,.0f} {kpi_unit}")
                    else:
                        st.metric("Improvement", f"{improvement:.2f} {kpi_unit}")
                
                with col5:
                    start_year = st.number_input(
                        "Benefit Start Year",
                        min_value=1,
                        max_value=st.session_state.project_data.get('project_duration', 5),
                        value=benefit.get('start_year', 1),
                        key=f"start_{i}"
                    )
                
                with col6:
                    annual_growth = st.number_input(
                        "Annual Growth (%)",
                        min_value=0.0,
                        max_value=50.0,
                        value=benefit.get('annual_growth', 0.0),
                        step=0.5,
                        key=f"growth_{i}",
                        help="Annual percentage increase in benefit value"
                    )
                
                # Display calculated benefit with explanation
                if annual_benefit > 0:
                    if "Revenue per Customer" in kpi_name or "revenue per customer" in kpi_name.lower():
                        st.success(f"💰 **Annual Benefit: ${annual_benefit:,.2f}**")
                        st.caption(f"Calculation: ${improvement:.2f} revenue increase per customer × {annual_customer_volume:,} customers")
                    elif "AHT" in kpi_name or "Average Handling Time" in kpi_name:
                        st.success(f"💰 **Annual Benefit: ${annual_benefit:,.2f}**")
                        st.caption(f"Calculation: {improvement:.2f} {kpi_unit} × {annual_volume:,} calls × ${financial_impact:.2f} per {kpi_unit}")
                    else:
                        st.success(f"💰 **Annual Benefit: ${annual_benefit:,.2f}**")
                        st.caption(f"Calculation: {improvement:.2f} improvement × ${financial_impact:.2f} per unit")
                else:
                    if "Revenue per Customer" in kpi_name or "revenue per customer" in kpi_name.lower():
                        st.info("Enter current revenue per customer, target revenue per customer, and annual volume of customers to calculate benefit")
                    elif "AHT" in kpi_name or "Average Handling Time" in kpi_name:
                        st.info("Enter baseline, target, annual volume, and cost per unit to calculate benefit")
                    else:
                        st.info("Enter baseline, target, and financial impact values to calculate benefit")
                
                # Update session state with calculated values
                update_data = {
                    'baseline_value': baseline_value,
                    'target_value': target_value,
                    'financial_impact_per_unit': financial_impact,
                    'annual_value': annual_benefit,
                    'start_year': start_year,
                    'annual_growth': annual_growth
                }
                
                # Add volume data for specific KPI types
                if "Revenue per Customer" in kpi_name or "revenue per customer" in kpi_name.lower():
                    update_data['annual_customer_volume'] = annual_customer_volume
                elif "AHT" in kpi_name or "Average Handling Time" in kpi_name:
                    update_data['annual_volume'] = annual_volume
                
                st.session_state.benefits[i].update(update_data)
    
    st.markdown("---")
    
    # Additional Custom Benefits Section
    st.subheader("➕ Additional Custom Benefits")
    st.markdown("*Add any additional benefits not covered by your KPIs.*")
    
    # Custom benefit form
    with st.form("custom_benefit_form"):
        
        col1, col2 = st.columns(2)
        
        with col1:
            benefit_name = st.text_input(
                "Benefit Name*",
                placeholder="e.g., Brand Value Improvement, Risk Reduction"
            )
            
            benefit_type = st.selectbox(
                "Benefit Type*",
                options=["Choose One", "Cost Reduction", "Revenue Increase", "Productivity Gain", "Risk Mitigation", "Quality Improvement", "Other"]
            )
            
            annual_value = st.number_input(
                "Annual Benefit Value ($)*",
                min_value=0.0,
                value=0.0
            )
        
        with col2:
            start_year = st.number_input(
                "Benefit Start Year*",
                min_value=1,
                max_value=st.session_state.project_data.get('project_duration', 5),
                value=1
            )
            
            annual_growth = st.number_input(
                "Annual Growth Rate (%)",
                min_value=0.0,
                max_value=50.0,
                value=0.0,
                step=0.5,
                help="Annual percentage increase in benefit value"
            )
            
            confidence_level = st.selectbox(
                "Confidence Level*",
                options=["Choose One", "High (90%+)", "Medium (70-89%)", "Low (50-69%)"]
            )
        
        description = st.text_area(
            "Description",
            placeholder="Detailed description of how this benefit will be achieved..."
        )
        
        submitted = st.form_submit_button("Add Custom Benefit")
        
        if submitted:
            if (benefit_name and benefit_type != "Choose One" and 
                confidence_level != "Choose One" and annual_value > 0):
                
                new_benefit = {
                    'name': benefit_name,
                    'type': benefit_type,
                    'annual_value': annual_value,
                    'start_year': start_year,
                    'annual_growth': annual_growth,
                    'confidence_level': confidence_level,
                    'description': description,
                    'is_kpi_based': False
                }
                st.session_state.benefits.append(new_benefit)
                st.success("✅ Custom benefit item added successfully!")
                st.rerun()
            else:
                st.error("⚠️ Please fill in all required fields and ensure annual value > 0")
    
    # Benefit Summary Section
    st.markdown("---")
    st.subheader("📊 Benefits Summary")
    
    if st.session_state.benefits:
        # Calculate totals
        total_annual_benefits = sum([benefit['annual_value'] for benefit in st.session_state.benefits if benefit['annual_value'] > 0])
        kpi_based_benefits = [b for b in st.session_state.benefits if b.get('is_kpi_based', False) and b['annual_value'] > 0]
        custom_benefits = [b for b in st.session_state.benefits if not b.get('is_kpi_based', False) and b['annual_value'] > 0]
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Annual Benefits", f"${total_annual_benefits:,.2f}")
        
        with col2:
            st.metric("KPI-Based Benefits", len(kpi_based_benefits))
        
        with col3:
            st.metric("Custom Benefits", len(custom_benefits))
        
        with col4:
            project_duration = st.session_state.project_data.get('project_duration', 5)
            total_project_benefits = total_annual_benefits * project_duration
            st.metric("Total Project Value", f"${total_project_benefits:,.2f}")
        
        # Detailed breakdown
        if total_annual_benefits > 0:
            st.subheader("Benefit Breakdown")
            
            # Create breakdown chart
            if kpi_based_benefits or custom_benefits:
                benefit_data = []
                
                for benefit in kpi_based_benefits:
                    benefit_data.append({
                        'name': benefit['kpi_name'],
                        'value': benefit['annual_value'],
                        'type': 'KPI-Based'
                    })
                
                for benefit in custom_benefits:
                    benefit_data.append({
                        'name': benefit['name'],
                        'value': benefit['annual_value'],
                        'type': 'Custom'
                    })
                
                if benefit_data:
                    benefit_df = pd.DataFrame(benefit_data)
                    fig = px.bar(benefit_df, x='name', y='value', color='type',
                               title="Annual Benefits by Source",
                               labels={'value': 'Annual Benefit ($)', 'name': 'Benefit Source'})
                    fig.update_layout(xaxis_tickangle=45)
                    st.plotly_chart(fig, use_container_width=True)
        
        if total_annual_benefits > 0:
            st.success(f"✅ Benefits totaling ${total_annual_benefits:,.2f} annually have been calculated!")
        else:
            st.info("💡 Enter baseline values, targets, and financial impact to calculate benefits")
    else:
        st.warning("⚠️ Please define KPIs in Step 3 to begin benefit calculations.")

def roi_calculation_step():
    st.header("6. ROI Calculation")
    
    if not st.session_state.costs or not st.session_state.benefits:
        st.warning("⚠️ Please define costs and benefits before calculating ROI.")
        return
    
    # Get project parameters
    project_duration = st.session_state.project_data.get('project_duration', 5)
    discount_rate = st.session_state.project_data.get('discount_rate', 10.0) / 100
    currency = st.session_state.project_data.get('currency', 'USD')
    
    # Process costs and benefits into correct format
    formatted_costs = []
    for cost in st.session_state.costs:
        if cost['type'] == 'One-time':
            timing = f"Year {cost['start_year']}"
        else:
            timing = "Recurring Annual" if cost['start_year'] == 1 else f"Year {cost['start_year']}"
        
        formatted_costs.append({
            'name': cost['name'],
            'amount': cost['amount'],
            'timing': timing,
            'type': cost['type'],
            'growth_rate': cost.get('annual_growth', 0)
        })
    
    formatted_benefits = []
    for benefit in st.session_state.benefits:
        formatted_benefits.append({
            'name': benefit['name'],
            'annual_amount': benefit['annual_value'],
            'start_year': f"Year {benefit['start_year']}",
            'growth_rate': benefit.get('annual_growth', 0)
        })
    
    # Calculate financial metrics
    calculator = FinancialCalculator(formatted_costs, formatted_benefits, project_duration, discount_rate)
    
    # Calculate results
    cash_flows = calculator.calculate_yearly_cash_flows()
    npv = calculator.calculate_npv(cash_flows)
    roi_percentage = calculator.calculate_roi(cash_flows)
    payback_period = calculator.calculate_payback_period(cash_flows)
    irr = calculator.calculate_irr(cash_flows)
    
    # Display results
    st.subheader("Financial Analysis Results")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        npv_color = "normal" if npv >= 0 else "inverse"
        st.metric("Net Present Value (NPV)", f"{currency} {npv:,.0f}", delta_color=npv_color)
    
    with col2:
        roi_color = "normal" if roi_percentage >= 0 else "inverse"
        st.metric("ROI", f"{roi_percentage:.1f}%", delta_color=roi_color)
    
    with col3:
        if payback_period > 0 and payback_period <= project_duration:
            st.metric("Payback Period", f"{payback_period:.1f} years")
        else:
            st.metric("Payback Period", "Beyond project timeline")
    
    with col4:
        if irr is not None:
            st.metric("Internal Rate of Return (IRR)", f"{irr:.1f}%")
        else:
            st.metric("Internal Rate of Return (IRR)", "N/A")
    
    # Cash flow chart
    st.subheader("Cash Flow Analysis")
    
    years = list(range(0, project_duration + 1))
    
    fig = go.Figure()
    
    # Calculate net and cumulative cash flows
    net_cash_flows = [cash_flows['benefits'][i] - cash_flows['costs'][i] for i in range(len(years))]
    cumulative_cash_flows = []
    cumulative = 0
    for net_flow in net_cash_flows:
        cumulative += net_flow
        cumulative_cash_flows.append(cumulative)
    
    fig.add_trace(go.Bar(
        x=years,
        y=[-cash_flows['costs'][i] for i in range(len(years))],
        name='Costs',
        marker_color='red',
        opacity=0.7
    ))
    
    fig.add_trace(go.Bar(
        x=years,
        y=[cash_flows['benefits'][i] for i in range(len(years))],
        name='Benefits',
        marker_color='green',
        opacity=0.7
    ))
    
    fig.add_trace(go.Scatter(
        x=years,
        y=net_cash_flows,
        mode='lines+markers',
        name='Net Cash Flow',
        line=dict(color='blue', width=3),
        marker=dict(size=8)
    ))
    
    fig.add_trace(go.Scatter(
        x=years,
        y=cumulative_cash_flows,
        mode='lines+markers',
        name='Cumulative Cash Flow',
        line=dict(color='purple', width=3, dash='dash'),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Project Cash Flow Analysis",
        xaxis_title="Year",
        yaxis_title=f"Amount ({currency})",
        barmode='relative',
        hovermode='x unified',
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Cash flow table
    st.subheader("Detailed Cash Flow Breakdown")
    
    cash_flow_data = []
    for i, year in enumerate(years):
        cash_flow_data.append({
            'Year': year,
            'Costs': f"{currency} {cash_flows['costs'][i]:,.0f}",
            'Benefits': f"{currency} {cash_flows['benefits'][i]:,.0f}",
            'Net Cash Flow': f"{currency} {net_cash_flows[i]:,.0f}",
            'Cumulative Cash Flow': f"{currency} {cumulative_cash_flows[i]:,.0f}"
        })
    
    df_cash_flows = pd.DataFrame(cash_flow_data)
    st.dataframe(df_cash_flows, use_container_width=True)
    
    # Investment decision
    st.subheader("Investment Decision Guidance")
    
    if npv > 0 and roi_percentage > discount_rate * 100:
        st.success("✅ **RECOMMENDED**: This project shows positive financial returns and exceeds the required rate of return.")
    elif npv > 0:
        st.info("ℹ️ **CONSIDER**: This project has positive NPV but ROI is below the discount rate. Consider strategic value.")
    else:
        st.error("❌ **NOT RECOMMENDED**: This project shows negative financial returns based on current assumptions.")
    
    # Risk assessment
    st.subheader("Risk Assessment")
    
    high_confidence_benefits = sum(b['annual_value'] for b in st.session_state.benefits if 'High' in b['confidence_level'])
    total_benefits = sum(b['annual_value'] for b in st.session_state.benefits)
    
    if total_benefits > 0:
        confidence_ratio = high_confidence_benefits / total_benefits
        if confidence_ratio >= 0.7:
            st.success(f"✅ **LOW RISK**: {confidence_ratio:.0%} of benefits are high confidence")
        elif confidence_ratio >= 0.4:
            st.warning(f"⚠️ **MEDIUM RISK**: {confidence_ratio:.0%} of benefits are high confidence")
        else:
            st.error(f"❌ **HIGH RISK**: Only {confidence_ratio:.0%} of benefits are high confidence")

def results_export_step():
    st.header("7. Results & Export")
    st.markdown("Summary of your Value Engineering analysis and export options.")
    
    # Project summary
    st.subheader("Project Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Project Details:**")
        st.write(f"• Name: {st.session_state.project_data.get('project_name', 'Not set')}")
        st.write(f"• Type: {st.session_state.project_data.get('project_type', 'Not set')}")
        st.write(f"• Duration: {st.session_state.project_data.get('project_duration', 0)} years")
        st.write(f"• Business Case Type: {st.session_state.project_data.get('business_case_type', 'Not set')}")
    
    with col2:
        st.write("**Analysis Components:**")
        st.write(f"• Business Objectives: {len(st.session_state.business_objectives)}")
        st.write(f"• KPIs: {len(st.session_state.kpis)}")
        st.write(f"• Cost Items: {len(st.session_state.costs)}")
        st.write(f"• Benefit Items: {len(st.session_state.benefits)}")
    
    # Financial summary
    if st.session_state.costs and st.session_state.benefits:
        st.subheader("Financial Summary")
        
        # Recalculate for display
        project_duration = st.session_state.project_data.get('project_duration', 5)
        discount_rate = st.session_state.project_data.get('discount_rate', 10.0) / 100
        currency = st.session_state.project_data.get('currency', 'USD')
        
        # Process costs and benefits into correct format
        formatted_costs = []
        for cost in st.session_state.costs:
            if cost['type'] == 'One-time':
                timing = f"Year {cost['start_year']}"
            else:
                timing = "Recurring Annual" if cost['start_year'] == 1 else f"Year {cost['start_year']}"
            
            formatted_costs.append({
                'name': cost['name'],
                'amount': cost['amount'],
                'timing': timing,
                'type': cost['type'],
                'growth_rate': cost.get('annual_growth', 0)
            })
        
        formatted_benefits = []
        for benefit in st.session_state.benefits:
            formatted_benefits.append({
                'name': benefit['name'],
                'annual_amount': benefit['annual_value'],
                'start_year': f"Year {benefit['start_year']}",
                'growth_rate': benefit.get('annual_growth', 0)
            })
        
        calculator = FinancialCalculator(formatted_costs, formatted_benefits, project_duration, discount_rate)
        cash_flows = calculator.calculate_yearly_cash_flows()
        npv = calculator.calculate_npv(cash_flows)
        roi_percentage = calculator.calculate_roi(cash_flows)
        payback_period = calculator.calculate_payback_period(cash_flows)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Net Present Value", f"{currency} {npv:,.0f}")
        with col2:
            st.metric("ROI", f"{roi_percentage:.1f}%")
        with col3:
            if payback_period > 0 and payback_period <= project_duration:
                st.metric("Payback Period", f"{payback_period:.1f} years")
            else:
                st.metric("Payback Period", "Beyond timeline")
    
    # Export options
    st.subheader("Export Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📊 Generate Excel Report", use_container_width=True):
            try:
                # Get project parameters for calculations
                project_duration = st.session_state.project_data.get('project_duration', 5)
                discount_rate = st.session_state.project_data.get('discount_rate', 10.0) / 100
                
                # Calculate results for export
                if st.session_state.costs and st.session_state.benefits:
                    # Process costs and benefits into correct format
                    formatted_costs = []
                    for cost in st.session_state.costs:
                        if cost['type'] == 'One-time':
                            timing = f"Year {cost['start_year']}"
                        else:
                            timing = "Recurring Annual" if cost['start_year'] == 1 else f"Year {cost['start_year']}"
                        
                        formatted_costs.append({
                            'name': cost['name'],
                            'amount': cost['amount'],
                            'timing': timing,
                            'type': cost['type'],
                            'growth_rate': cost.get('annual_growth', 0)
                        })
                    
                    formatted_benefits = []
                    for benefit in st.session_state.benefits:
                        formatted_benefits.append({
                            'name': benefit['name'],
                            'annual_amount': benefit['annual_value'],
                            'start_year': f"Year {benefit['start_year']}",
                            'growth_rate': benefit.get('annual_growth', 0)
                        })
                    
                    calculator = FinancialCalculator(formatted_costs, formatted_benefits, project_duration, discount_rate)
                    cash_flows = calculator.calculate_yearly_cash_flows()
                    npv = calculator.calculate_npv(cash_flows)
                    roi_percentage = calculator.calculate_roi(cash_flows)
                    payback_period = calculator.calculate_payback_period(cash_flows)
                    irr = calculator.calculate_irr(cash_flows)
                    
                    results = {
                        'npv': npv,
                        'roi': roi_percentage,
                        'payback_period': payback_period,
                        'irr': irr,
                        'total_investment': sum(cost['amount'] for cost in st.session_state.costs if cost['type'] == 'One-time'),
                        'total_benefits': sum(benefit['annual_value'] for benefit in st.session_state.benefits) * project_duration,
                        'net_benefit': npv
                    }
                else:
                    results = {}
                
                exporter = DataExporter(
                    project_data=st.session_state.project_data,
                    objectives=st.session_state.business_objectives,
                    kpis=st.session_state.kpis,
                    costs=st.session_state.costs,
                    benefits=st.session_state.benefits,
                    results=results
                )
                
                excel_buffer = exporter.export_to_excel()
                
                if excel_buffer:
                    project_name = st.session_state.project_data.get('project_name', 'Value_Engineering_Analysis')
                    filename = f"{project_name.replace(' ', '_')}_ROI_Analysis.xlsx"
                    
                    st.download_button(
                        label="📥 Download Excel Report",
                        data=excel_buffer,
                        file_name=filename,
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                    st.success("✅ Excel report generated successfully!")
                else:
                    st.error("❌ Failed to generate Excel report")
            except Exception as e:
                st.error(f"❌ Error generating report: {str(e)}")
    
    with col2:
        if st.button("📑 Generate PowerPoint Presentation", use_container_width=True):
            try:
                # Get project parameters for calculations
                project_duration = st.session_state.project_data.get('project_duration', 5)
                discount_rate = st.session_state.project_data.get('discount_rate', 10.0) / 100
                
                # Calculate results for export
                roi_results = None
                if st.session_state.costs and st.session_state.benefits:
                    # Process costs and benefits into correct format
                    formatted_costs = []
                    for cost in st.session_state.costs:
                        if cost['type'] == 'One-time':
                            timing = f"Year {cost['start_year']}"
                        else:
                            timing = "Recurring Annual" if cost['start_year'] == 1 else f"Year {cost['start_year']}"
                        
                        formatted_costs.append({
                            'name': cost['name'],
                            'amount': cost['amount'],
                            'timing': timing,
                            'type': cost['type'],
                            'growth_rate': cost.get('annual_growth', 0)
                        })
                    
                    formatted_benefits = []
                    for benefit in st.session_state.benefits:
                        formatted_benefits.append({
                            'name': benefit['name'],
                            'annual_amount': benefit['annual_value'],
                            'start_year': f"Year {benefit['start_year']}",
                            'growth_rate': benefit.get('annual_growth', 0)
                        })
                    
                    calculator = FinancialCalculator(formatted_costs, formatted_benefits, project_duration, discount_rate)
                    cash_flows = calculator.calculate_yearly_cash_flows()
                    npv = calculator.calculate_npv(cash_flows)
                    roi_percentage = calculator.calculate_roi(cash_flows)
                    payback_period = calculator.calculate_payback_period(cash_flows)
                    irr = calculator.calculate_irr(cash_flows)
                    
                    roi_results = {
                        'npv': npv,
                        'roi': roi_percentage,
                        'payback_period': payback_period,
                        'irr': irr,
                        'total_investment': sum(cost['amount'] for cost in st.session_state.costs if cost['type'] == 'One-time'),
                        'total_benefits': sum(benefit['annual_value'] for benefit in st.session_state.benefits) * project_duration,
                        'net_benefit': npv
                    }
                
                # Create PowerPoint exporter
                ppt_exporter = PowerPointExporter(
                    project_data=st.session_state.project_data,
                    objectives=st.session_state.business_objectives,
                    kpis=st.session_state.kpis,
                    costs=st.session_state.costs,
                    benefits=st.session_state.benefits,
                    roi_results=roi_results
                )
                
                ppt_bytes = ppt_exporter.export_to_bytes()
                
                if ppt_bytes:
                    project_name = st.session_state.project_data.get('project_name', 'Business_Value_Assessment')
                    filename = f"{project_name.replace(' ', '_')}_Business_Value_Presentation.pptx"
                    
                    st.download_button(
                        label="📥 Download PowerPoint Presentation",
                        data=ppt_bytes,
                        file_name=filename,
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
                    )
                    st.success("✅ PowerPoint presentation generated successfully!")
                else:
                    st.error("❌ Failed to generate PowerPoint presentation")
            except Exception as e:
                st.error(f"❌ Error generating presentation: {str(e)}")
    
    # Data validation
    st.subheader("Data Validation")
    
    validation_issues = []
    
    if not st.session_state.project_data.get('project_name'):
        validation_issues.append("Project name is missing")
    
    if not st.session_state.business_objectives:
        validation_issues.append("No business objectives defined")
    
    if not st.session_state.kpis:
        validation_issues.append("No KPIs defined")
    
    if not st.session_state.costs:
        validation_issues.append("No costs defined")
    
    if not st.session_state.benefits:
        validation_issues.append("No benefits defined")
    
    if validation_issues:
        st.warning("⚠️ **Data Validation Issues:**")
        for issue in validation_issues:
            st.write(f"• {issue}")
    else:
        st.success("✅ **All Required Data Present**: Your analysis is complete!")
    
    # Reset option
    st.subheader("Reset Analysis")
    
    if st.button("🔄 Reset All Data", type="secondary"):
        if st.checkbox("I understand this will delete all data"):
            for key in ['project_data', 'business_objectives', 'kpis', 'costs', 'benefits']:
                if key in st.session_state:
                    if key == 'project_data':
                        st.session_state[key] = {}
                    else:
                        st.session_state[key] = []
            st.session_state.current_step = 1
            st.success("✅ All data has been reset!")
            st.rerun()

if __name__ == "__main__":
    main()