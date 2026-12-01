<<<<<<< HEAD
# Smart Delivery Route Optimization System

## 1. Project Overview

The Smart Delivery Route Optimization System is a Python-based
application designed to optimize delivery routes using Graph
Theory and Greedy Algorithms.

The system calculates shortest paths between delivery locations
and generates an optimized delivery sequence.

## 2. Objectives

- Find shortest paths between locations.
- Optimize delivery sequence.
- Calculate total delivery distance.
- Estimate delivery time.
- Visualize the road network.
- Compare optimized and alphabetical delivery routes.

## 3. Technologies Used

- Python
- Streamlit
- NetworkX
- Pandas
- Matplotlib

## 4. Algorithms Used

### Dijkstra's Shortest Path Algorithm

Used to calculate the minimum-distance path between two nodes
in a weighted graph.

### Greedy Nearest Neighbour Algorithm

Selects the nearest unvisited delivery location at each step
to generate a delivery sequence.

## 5. Project Features

- Interactive delivery location selection.
- Vehicle speed configuration.
- Service time configuration.
- Shortest path calculation.
- Greedy route optimization.
- Delivery time estimation.
- Graph-based route visualization.
- Distance comparison chart.
- Individual route leg analysis.

## 6. Project Structure

Smart_Delivery_Route_Optimization/
|
|-- app.py
|-- dashboard.py
|-- requirements.txt
|-- README.md
|-- Algorithm_Demo.txt
|
|-- assets/
    |-- project screenshots

## 7. Installation

Clone or download the project.

Install the required packages:

    python -m pip install -r requirements.txt

## 8. Run the Application

Execute the following command:

    python -m streamlit run dashboard.py

The application will open in your web browser.

## 9. Time Calculation

Driving Time = (Distance / Average Speed) * 60

Total Time = Driving Time + Service Time

## 10. Limitations

- The system uses sample road distances.
- It does not use real GPS coordinates.
- Live traffic conditions are not considered.
- The Greedy algorithm does not guarantee a globally
  optimal solution for every delivery arrangement.

## 11. Conclusion

The project demonstrates how Graph Theory, Dijkstra's
Shortest Path Algorithm and Greedy Nearest Neighbour
can be used to solve a delivery route optimization problem.

The interactive dashboard presents route information,
distance calculations, delivery time estimates and
graph visualization.
=======
# DSA_Capstone_Smart_Delivery_Route_Optimization
>>>>>>> 1cc426a00411b895bc8d723f01742499a82db13a
