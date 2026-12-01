import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

from app import (
    G,
    greedy_delivery,
    calculate_delivery_time
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Delivery Route Optimization",
    page_icon="🚚",
    layout="wide"
)


# ==========================================
# 2. GRAPH POSITIONS
# ==========================================

positions = {
    "Depot": (0, 2),
    "A": (2, 3),
    "B": (2, 1),
    "C": (4, 0),
    "D": (4, 3),
    "E": (6, 2),
    "F": (6, 0),
    "G": (8, 1)
}


# ==========================================
# 3. DISTANCE CALCULATION FUNCTION
# ==========================================

def calculate_order_distance(start, stops):

    current = start
    total_distance = 0

    for stop in stops:

        distance = nx.dijkstra_path_length(
            G,
            current,
            stop,
            weight="weight"
        )

        total_distance += distance
        current = stop

    return total_distance


# ==========================================
# 4. PAGE TITLE
# ==========================================

st.title("🚚 Smart Delivery Route Optimization System")

st.markdown(
    """
    ### DSA Capstone Project

    Optimize delivery routes using Dijkstra's Shortest Path
    and Greedy Nearest Neighbour algorithms.
    """
)

st.divider()


# ==========================================
# 5. SIDEBAR SETTINGS
# ==========================================

st.sidebar.title("Delivery Settings")

available_stops = ["A", "B", "C", "D", "E", "F", "G"]

selected_stops = st.sidebar.multiselect(
    "Select Delivery Locations",
    available_stops,
    default=["A", "B", "D"]
)

average_speed = st.sidebar.slider(
    "Average Vehicle Speed (km/hour)",
    10, 100, 30
)

service_time = st.sidebar.slider(
    "Service Time per Delivery (minutes)",
    0, 30, 5
)


# ==========================================
# 6. OPTIMIZATION
# ==========================================

if st.button("🚀 Optimize Route", type="primary"):

    if not selected_stops:

        st.warning("Please select at least one delivery location.")

    else:

        # Greedy optimized route
        sequence, route, distance = greedy_delivery(
            "Depot",
            selected_stops
        )

        # Delivery time calculation
        driving, service, total = calculate_delivery_time(
            distance,
            average_speed,
            len(selected_stops),
            service_time
        )

        # Alphabetical order comparison
        alphabetical_stops = sorted(selected_stops)

        alphabetical_distance = calculate_order_distance(
            "Depot",
            alphabetical_stops
        )

        distance_saved = alphabetical_distance - distance

        st.success("Route optimized successfully!")


        # ==================================
        # 7. KEY PERFORMANCE INDICATORS
        # ==================================

        st.header("Key Performance Indicators")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Distance",
            f"{distance:.2f} km"
        )

        col2.metric(
            "Total Time",
            f"{total:.2f} min"
        )

        col3.metric(
            "Delivery Stops",
            len(selected_stops)
        )

        col4.metric(
            "Driving Time",
            f"{driving:.2f} min"
        )

        st.divider()


        # ==================================
        # 8. DELIVERY SEQUENCE
        # ==================================

        st.header("Optimized Delivery Sequence")

        st.info(" → ".join(sequence))

        st.subheader("Complete Road Route")

        st.write(" → ".join(route))

        st.divider()


        # ==================================
        # 9. DISTANCE COMPARISON
        # ==================================

        st.header("Distance Comparison")

        comparison_data = pd.DataFrame({
            "Route Type": [
                "Alphabetical Order",
                "Greedy Optimized Route"
            ],
            "Distance (km)": [
                alphabetical_distance,
                distance
            ]
        })

        st.bar_chart(
            comparison_data,
            x="Route Type",
            y="Distance (km)"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Alphabetical Route",
            f"{alphabetical_distance:.2f} km"
        )

        col2.metric(
            "Distance Saved",
            f"{distance_saved:.2f} km"
        )

        st.caption(
            "Comparison uses the alphabetical order of selected stops "
            "as a baseline. Both routes start at Depot and do not "
            "include a return journey."
        )

        st.divider()


        # ==================================
        # 10. GRAPH VISUALIZATION
        # ==================================

        st.header("Delivery Route Map")

        fig, ax = plt.subplots(figsize=(12, 6))

        # All road connections
        nx.draw_networkx_edges(
            G,
            positions,
            edge_color="grey",
            width=2,
            ax=ax
        )

        # Road distance labels
        edge_labels = nx.get_edge_attributes(G, "weight")

        nx.draw_networkx_edge_labels(
            G,
            positions,
            edge_labels=edge_labels,
            font_size=9,
            ax=ax
        )

        # All nodes
        nx.draw_networkx_nodes(
            G,
            positions,
            node_color="white",
            edgecolors="blue",
            node_size=1000,
            linewidths=2,
            ax=ax
        )

        # Depot
        nx.draw_networkx_nodes(
            G,
            positions,
            nodelist=["Depot"],
            node_color="green",
            node_size=1200,
            ax=ax
        )

        # Selected delivery stops
        nx.draw_networkx_nodes(
            G,
            positions,
            nodelist=selected_stops,
            node_color="yellow",
            node_size=1100,
            ax=ax
        )

        # Optimized route
        route_edges = list(zip(route[:-1], route[1:]))

        nx.draw_networkx_edges(
            G,
            positions,
            edgelist=route_edges,
            edge_color="red",
            width=4,
            ax=ax
        )

        # Node labels
        nx.draw_networkx_labels(
            G,
            positions,
            font_size=10,
            font_weight="bold",
            ax=ax
        )

        ax.set_title("Optimized Delivery Road Network")
        ax.axis("off")

        st.pyplot(fig)

        plt.close(fig)

        st.caption(
            "Green: Depot | Yellow: Selected Stops | "
            "Blue: Other Locations | Red: Optimized Route"
        )

        st.divider()


        # ==================================
        # 11. DELIVERY TIME ANALYSIS
        # ==================================

        st.header("Delivery Time Analysis")

        time_data = pd.DataFrame({
            "Activity": ["Driving Time", "Service Time"],
            "Minutes": [driving, service]
        })

        st.bar_chart(
            time_data,
            x="Activity",
            y="Minutes"
        )

        st.divider()


        # ==================================
        # 12. INDIVIDUAL ROUTE LEG ANALYSIS
        # ==================================

        st.header("Individual Route Leg Analysis")

        route_data = []

        for i in range(len(sequence) - 1):

            start = sequence[i]
            end = sequence[i + 1]

            path = nx.dijkstra_path(
                G,
                start,
                end,
                weight="weight"
            )

            leg_distance = nx.dijkstra_path_length(
                G,
                start,
                end,
                weight="weight"
            )

            route_data.append({
                "From": start,
                "To": end,
                "Road Path": " → ".join(path),
                "Distance (km)": leg_distance
            })

        route_df = pd.DataFrame(route_data)

        st.dataframe(
            route_df,
            use_container_width=True
        )

        if not route_df.empty:

            st.subheader("Distance of Each Delivery Leg")

            st.bar_chart(
                route_df,
                x="To",
                y="Distance (km)"
            )

        st.divider()


        # ==================================
        # 13. ALGORITHM INFORMATION
        # ==================================

        st.header("Algorithm Information")

        with st.expander("Dijkstra's Shortest Path"):

            st.write(
                "Dijkstra's algorithm finds the shortest path "
                "between two nodes in a weighted graph."
            )

        with st.expander("Greedy Nearest Neighbour"):

            st.write(
                "The algorithm selects the nearest unvisited "
                "delivery stop at every step."
            )

        with st.expander("Time Calculation"):

            st.latex(
                r"Driving\ Time = \frac{Distance}{Speed} \times 60"
            )

            st.latex(
                r"Total\ Time = Driving\ Time + Service\ Time"
            )


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "DSA Capstone Project | Python | NetworkX | "
    "Pandas | Matplotlib | Streamlit"
)