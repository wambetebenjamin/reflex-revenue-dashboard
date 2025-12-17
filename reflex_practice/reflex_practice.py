import reflex as rx
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random

# --- PART 1: GENERATE FAKE BUSINESS DATA ---
def generate_data():
    categories = ["Electronics", "Clothing", "Home & Garden", "Software"]
    data = []
    for i in range(1, 21): 
        cat = random.choice(categories)
        price = random.randint(50, 500)
        data.append({
            "Order ID": f"ORD-{1000+i}",
            "Category": cat,
            "Price": price,
            "Status": "Completed"
        })
    return pd.DataFrame(data)

# --- PART 2: THE STATE (BACKEND) ---
class DashboardState(rx.State):
    _data: pd.DataFrame = generate_data()
    
    # We convert the dataframe to a list of dictionaries for the table
    orders: list[dict] = _data.to_dict('records')
    
    total_revenue: str = f"${_data['Price'].sum():,}"
    average_order: str = f"${int(_data['Price'].mean())}"
    total_orders: int = len(_data)

    # Chart Logic with correct Type Hint
    @rx.var
    def chart_data(self) -> go.Figure:
        df_grouped = self._data.groupby("Category")["Price"].sum().reset_index()
        fig = px.bar(
            df_grouped, 
            x="Category", 
            y="Price", 
            title="Revenue by Category",
            color="Category",
            template="plotly_white"
        )
        return fig

    def refresh_data(self):
        self._data = generate_data()
        self.orders = self._data.to_dict('records')
        self.total_revenue = f"${self._data['Price'].sum():,}"
        self.average_order = f"${int(self._data['Price'].mean())}"
        self.total_orders = len(self._data)

# --- PART 3: THE UI COMPONENTS ---

def kpi_card(title, value, icon):
    return rx.vstack(
        rx.text(title, font_size="14px", color="gray"),
        rx.heading(value, size="6"),
        padding="4",
        bg="white",
        border="1px solid #eaeaea",
        border_radius="10px",
        width="100%",
        box_shadow="sm"
    )

def index():
    return rx.vstack(
        # HEADER
        rx.hstack(
            rx.heading("RevenueOps Dashboard", size="7"),
            rx.button("Refresh Data", on_click=DashboardState.refresh_data),
            justify="between",
            width="100%",
            padding_bottom="4"
        ),

        # KPI SECTION
        rx.grid(
            kpi_card("Total Revenue", DashboardState.total_revenue, "dollar-sign"),
            kpi_card("Avg. Order Value", DashboardState.average_order, "trending-up"),
            kpi_card("Total Orders", DashboardState.total_orders, "shopping-cart"),
            columns="3",
            spacing="4",
            width="100%",
            padding_bottom="6"
        ),

        # CHART SECTION
        rx.box(
            rx.plotly(data=DashboardState.chart_data, height="400px"),
            bg="white",
            padding="4",
            border="1px solid #eaeaea",
            border_radius="10px",
            width="100%",
            margin_bottom="6"
        ),

        # DATA TABLE SECTION
        rx.heading("Recent Transactions", size="5", margin_bottom="2"),
        
        # FIX IS HERE: We added the 'columns' list
        rx.data_table(
            data=DashboardState.orders,
            columns=["Order ID", "Category", "Price", "Status"],
            pagination=True,
            search=True,
            sort=True,
        ),
        
        padding="6",
        bg="#f9f9f9",
        min_height="100vh"
    )

app = rx.App()
app.add_page(index)