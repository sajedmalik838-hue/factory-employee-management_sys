
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Factory Employee Database",
    page_icon="🏭",
    layout="wide"
)

# Database connection
def get_connection():
    conn = sqlite3.connect('factory_employees.db', check_same_thread=False)
    return conn

# Initialize database
def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            age INTEGER NOT NULL,
            salary INTEGER NOT NULL
        )
    ''')
    
    # Check if table is empty
    cursor.execute('SELECT COUNT(*) FROM employees')
    count = cursor.fetchone()[0]
    
    if count == 0:
        # Insert initial data
        employees_data = [
            (1, "Ahmed Khan", "Production", 32, 55000),
            (2, "Ali Raza", "Production", 28, 42000),
            (3, "Bilal Ahmed", "Production", 26, 38000),
            (4, "Usman Tariq", "Production", 35, 65000),
            (5, "Hamza Malik", "Production", 29, 45000),
            (6, "Saad Hussain", "Production", 31, 50000),
            (7, "Faisal Mehmood", "Production", 37, 70000),
            (8, "Imran Sheikh", "Production", 34, 62000),
            (9, "Kamran Iqbal", "Production", 40, 78000),
            (10, "Rizwan Ali", "Production", 33, 60000),
            (11, "Salman Butt", "Quality Control", 30, 48000),
            (12, "Adeel Nawaz", "Quality Control", 36, 72000),
            (13, "Shahid Abbas", "Quality Control", 42, 85000),
            (14, "Owais Anjum", "Quality Control", 27, 40000),
            (15, "Hassan Rauf", "Quality Control", 34, 68000),
            (16, "Zubair Khan", "Quality Control", 29, 45000),
            (17, "Naveed Akram", "Quality Control", 38, 75000),
            (18, "Danish Farooq", "Maintenance", 31, 52000),
            (19, "Asif Mehmood", "Maintenance", 39, 80000),
            (20, "Waqas Ahmed", "Maintenance", 28, 46000),
            (21, "Farhan Yousaf", "Maintenance", 41, 90000),
            (22, "Adnan Saeed", "Maintenance", 35, 70000),
            (23, "Shoaib Malik", "Maintenance", 33, 60000),
            (24, "Shahzaib Ali", "Maintenance", 26, 42000),
            (25, "Arslan Javed", "Maintenance", 44, 95000),
            (26, "Umar Farooq", "Logistics", 29, 48000),
            (27, "Tahir Hussain", "Logistics", 37, 72000),
            (28, "Nauman Akhtar", "Logistics", 34, 65000),
            (29, "Muneeb Khan", "Logistics", 27, 43000),
            (30, "Irfan Ali", "Logistics", 40, 82000),
            (31, "Junaid Abbas", "Logistics", 36, 70000),
            (32, "Ahsan Raza", "Logistics", 31, 56000),
            (33, "Khalid Mehmood", "Logistics", 45, 98000),
            (34, "Yasir Arafat", "Health & Safety", 35, 75000),
            (35, "Rehan Qureshi", "Health & Safety", 42, 90000),
            (36, "Atif Latif", "Health & Safety", 28, 50000),
            (37, "Mohsin Raza", "Health & Safety", 39, 85000),
            (38, "Zeeshan Haider", "Health & Safety", 33, 68000),
            (39, "Faheem Akhtar", "Health & Safety", 41, 88000),
            (40, "Noman Ali", "Health & Safety", 30, 60000),
            (41, "Sameer Iqbal", "Production", 25, 35000),
            (42, "Abrar Hussain", "Production", 38, 72000),
            (43, "Talha Noor", "Quality Control", 24, 32000),
            (44, "Sami Ullah", "Maintenance", 27, 45000),
            (45, "Shahbaz Khan", "Logistics", 26, 40000),
            (46, "Haris Mehmood", "Logistics", 32, 58000),
            (47, "Aqib Javed", "Quality Control", 23, 30000),
            (48, "Waleed Raza", "Maintenance", 29, 47000),
            (49, "Ehtisham Ali", "Health & Safety", 26, 42000),
            (50, "Sohail Ahmed", "Production", 36, 68000)
        ]
        
        cursor.executemany('''
            INSERT INTO employees (id, name, department, age, salary)
            VALUES (?, ?, ?, ?, ?)
        ''', employees_data)
        
        conn.commit()
    
    conn.close()

# CRUD Operations
def get_all_employees(filters=None):
    conn = get_connection()
    
    query = "SELECT * FROM employees WHERE 1=1"
    params = []
    
    if filters:
        if filters.get('department') and filters['department'] != 'All':
            query += " AND department = ?"
            params.append(filters['department'])
        
        if filters.get('min_age'):
            query += " AND age >= ?"
            params.append(filters['min_age'])
        
        if filters.get('max_age'):
            query += " AND age <= ?"
            params.append(filters['max_age'])
        
        if filters.get('min_salary'):
            query += " AND salary >= ?"
            params.append(filters['min_salary'])
        
        if filters.get('max_salary'):
            query += " AND salary <= ?"
            params.append(filters['max_salary'])
    
    query += " ORDER BY id"
    
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def add_employee(name, department, age, salary):
    conn = get_connection()
    cursor = conn.cursor()
    
    # Get the next sequential ID
    cursor.execute('SELECT COALESCE(MAX(id), 0) + 1 FROM employees')
    next_id = cursor.fetchone()[0]
    
    cursor.execute('''
        INSERT INTO employees (id, name, department, age, salary)
        VALUES (?, ?, ?, ?, ?)
    ''', (next_id, name, department, age, salary))
    
    conn.commit()
    conn.close()

def update_employee(emp_id, name, department, age, salary):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE employees
        SET name = ?, department = ?, age = ?, salary = ?
        WHERE id = ?
    ''', (name, department, age, salary, emp_id))
    
    conn.commit()
    conn.close()

def delete_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    # Delete the employee
    cursor.execute('DELETE FROM employees WHERE id = ?', (emp_id,))
    
    # Renumber all IDs greater than the deleted ID
    cursor.execute('''
        UPDATE employees 
        SET id = id - 1 
        WHERE id > ?
    ''', (emp_id,))
    
    conn.commit()
    conn.close()

def get_employee_by_id(emp_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM employees WHERE id = ?', (emp_id,))
    employee = cursor.fetchone()
    
    conn.close()
    return employee

def renumber_all_ids():
    """Renumber all employee IDs to be sequential starting from 1"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create a temporary table with sequential IDs
    cursor.execute('DROP TABLE IF EXISTS employees_temp')
    cursor.execute('''
        CREATE TABLE employees_temp (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            age INTEGER NOT NULL,
            salary INTEGER NOT NULL
        )
    ''')
    
    # Copy all employees in order and assign new sequential IDs
    cursor.execute('SELECT name, department, age, salary FROM employees ORDER BY id')
    employees = cursor.fetchall()
    
    new_id = 1
    for emp in employees:
        cursor.execute('''
            INSERT INTO employees_temp (id, name, department, age, salary)
            VALUES (?, ?, ?, ?, ?)
        ''', (new_id, emp[0], emp[1], emp[2], emp[3]))
        new_id += 1
    
    # Replace old table with new table
    cursor.execute('DROP TABLE employees')
    cursor.execute('ALTER TABLE employees_temp RENAME TO employees')
    
    conn.commit()
    conn.close()


# Initialize database
init_db()

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .block-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    }
    h1 {
        color: #667eea;
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    h2 {
        color: #764ba2;
        font-weight: 700;
        margin-top: 2rem;
    }
    h3 {
        color: #667eea;
        font-weight: 600;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem 0.5rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        text-align: center;
        min-height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        overflow: hidden;
    }
    .metric-card h3 {
        font-size: 0.9rem !important;
        word-wrap: break-word;
        margin: 0 !important;
        padding: 0 0.5rem;
    }
    .metric-card h1 {
        font-size: 2rem !important;
        word-wrap: break-word;
        margin: 0.5rem 0 0 0 !important;
        padding: 0 0.5rem;
        line-height: 1.2;
    }
    </style>
    """, unsafe_allow_html=True)

# Header
st.markdown("<h1>🏭 Factory Employee Database</h1>", unsafe_allow_html=True)

# Sidebar for operations
st.sidebar.title("📋 Operations")
operation = st.sidebar.radio(
    "Choose an operation:",
    ["View Employees", "Add Employee", "Update Employee", "Delete Employee"]
)

# Add ID fix button
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔧 Maintenance")
if st.sidebar.button("🔄 Fix ID Numbering"):
    renumber_all_ids()
    st.sidebar.success("✅ All IDs renumbered sequentially!")
    st.rerun()


# Main content
if operation == "View Employees":
    st.header("👥 Employee Directory")
    
    # Filters
    st.subheader("🔍 Filters")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        department_filter = st.selectbox(
            "Department",
            ["All", "Production", "Quality Control", "Maintenance", "Logistics", "Health & Safety"]
        )
    
    with col2:
        st.write("**Age Range**")
        age_col1, age_col2 = st.columns(2)
        with age_col1:
            min_age = st.number_input("Min", min_value=18, max_value=100, value=18, key="min_age")
        with age_col2:
            max_age = st.number_input("Max", min_value=18, max_value=100, value=100, key="max_age")
    
    with col3:
        st.write("**Salary Range**")
        sal_col1, sal_col2 = st.columns(2)
        with sal_col1:
            min_salary = st.number_input("Min", min_value=0, max_value=1000000, value=0, step=5000, key="min_salary")
        with sal_col2:
            max_salary = st.number_input("Max", min_value=0, max_value=1000000, value=1000000, step=5000, key="max_salary")
    
    # Apply filters
    filters = {
        'department': department_filter,
        'min_age': min_age,
        'max_age': max_age,
        'min_salary': min_salary,
        'max_salary': max_salary
    }
    
    df = get_all_employees(filters)
    
    # Statistics
    st.subheader("📊 Statistics")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.markdown(f"""
            <div class="metric-card">
                <h3 style="color: white; margin: 0;">Total Employees</h3>
                <h1 style="color: white; margin: 10px 0;">{len(df)}</h1>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        avg_age = df['age'].mean() if len(df) > 0 else 0
        st.markdown(f"""
            <div class="metric-card">
                <h3 style="color: white; margin: 0;">Average Age</h3>
                <h1 style="color: white; margin: 10px 0;">{avg_age:.1f}</h1>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        avg_salary = df['salary'].mean() if len(df) > 0 else 0
        st.markdown(f"""
            <div class="metric-card">
                <h3 style="color: white; margin: 0;">Avg Salary</h3>
                <h1 style="color: white; margin: 10px 0;">₨{avg_salary:,.0f}</h1>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col4:
        total_salary = df['salary'].sum() if len(df) > 0 else 0
        st.markdown(f"""
            <div class="metric-card">
                <h3 style="color: white; margin: 0;">Total Payroll</h3>
                <h1 style="color: white; margin: 10px 0;">₨{total_salary:,.0f}</h1>
            </div>
        """, unsafe_allow_html=True)
    
    st.write("")
    
    # Display table
    st.subheader(f"📋 Employee List ({len(df)} employees)")
    if len(df) > 0:
        # Format salary column
        df['salary'] = df['salary'].apply(lambda x: f"₨{x:,}")
        st.dataframe(df, use_container_width=True, height=400, hide_index=True)
    else:
        st.info("No employees found with the selected filters.")

elif operation == "Add Employee":
    st.header("➕ Add New Employee")
    
    with st.form("add_employee_form"):
        name = st.text_input("Name*")
        department = st.selectbox(
            "Department*",
            ["Production", "Quality Control", "Maintenance", "Logistics", "Health & Safety"]
        )
        age = st.number_input("Age*", min_value=18, max_value=100, value=25)
        salary = st.number_input("Salary*", min_value=0, max_value=1000000, value=40000, step=1000)
        
        submitted = st.form_submit_button("Add Employee")
        
        if submitted:
            if name:
                add_employee(name, department, age, salary)
                st.success(f"✅ Employee '{name}' added successfully!")
                st.balloons()
            else:
                st.error("❌ Please fill in all required fields.")

elif operation == "Update Employee":
    st.header("✏️ Update Employee")
    
    # Get all employees
    all_employees = get_all_employees()
    
    if len(all_employees) > 0:
        # Create employee selection
        employee_options = {f"{row['id']} - {row['name']}": row['id'] for _, row in all_employees.iterrows()}
        selected_employee = st.selectbox("Select Employee to Update", list(employee_options.keys()))
        
        emp_id = employee_options[selected_employee]
        employee = get_employee_by_id(emp_id)
        
        if employee:
            with st.form("update_employee_form"):
                name = st.text_input("Name*", value=employee[1])
                department = st.selectbox(
                    "Department*",
                    ["Production", "Quality Control", "Maintenance", "Logistics", "Health & Safety"],
                    index=["Production", "Quality Control", "Maintenance", "Logistics", "Health & Safety"].index(employee[2])
                )
                age = st.number_input("Age*", min_value=18, max_value=100, value=employee[3])
                salary = st.number_input("Salary*", min_value=0, max_value=1000000, value=employee[4], step=1000)
                
                submitted = st.form_submit_button("Update Employee")
                
                if submitted:
                    if name:
                        update_employee(emp_id, name, department, age, salary)
                        st.success(f"✅ Employee '{name}' updated successfully!")
                        st.balloons()
                    else:
                        st.error("❌ Please fill in all required fields.")
    else:
        st.info("No employees in the database.")

elif operation == "Delete Employee":
    st.header("🗑️ Delete Employee")
    
    # Get all employees
    all_employees = get_all_employees()
    
    if len(all_employees) > 0:
        # Create employee selection
        employee_options = {f"{row['id']} - {row['name']} ({row['department']})": row['id'] for _, row in all_employees.iterrows()}
        selected_employee = st.selectbox("Select Employee to Delete", list(employee_options.keys()))
        
        emp_id = employee_options[selected_employee]
        employee = get_employee_by_id(emp_id)
        
        if employee:
            st.warning(f"⚠️ Are you sure you want to delete **{employee[1]}** from **{employee[2]}** department?")
            
            col1, col2 = st.columns([1, 4])
            with col1:
                if st.button("🗑️ Confirm Delete", type="primary"):
                    delete_employee(emp_id)
                    st.success(f"✅ Employee '{employee[1]}' deleted successfully!")
                    st.rerun()
    else:
        st.info("No employees in the database.")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #667eea; font-weight: 600;'>🏭 Factory Employee Management System | Built with Streamlit</p>",
    unsafe_allow_html=True
)
