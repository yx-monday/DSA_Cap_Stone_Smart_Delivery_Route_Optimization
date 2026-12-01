import networkx as nx


# ==========================================
# 1. CREATE WEIGHTED GRAPH
# ==========================================

G = nx.Graph()

roads = [
    ("Depot", "A", 3),
    ("Depot", "B", 5),
    ("Depot", "C", 8),
    ("A", "B", 2),
    ("A", "D", 4),
    ("B", "C", 3),
    ("B", "D", 6),
    ("C", "E", 4),
    ("C", "F", 5),
    ("D", "E", 2),
    ("D", "F", 7),
    ("E", "G", 3),
    ("F", "G", 2)
]

G.add_weighted_edges_from(roads)


# ==========================================
# 2. DIJKSTRA SHORTEST PATH
# ==========================================

def find_shortest_path(start, end):

    path = nx.dijkstra_path(
        G,
        source=start,
        target=end,
        weight="weight"
    )

    distance = nx.dijkstra_path_length(
        G,
        source=start,
        target=end,
        weight="weight"
    )

    return path, distance


# ==========================================
# 3. GREEDY NEAREST NEIGHBOUR
# ==========================================

def greedy_delivery(start, delivery_stops):

    current = start
    unvisited = list(delivery_stops)

    sequence = [start]
    complete_route = [start]

    total_distance = 0

    while unvisited:

        nearest_stop = min(
            unvisited,
            key=lambda stop: find_shortest_path(
                current, stop
            )[1]
        )

        path, distance = find_shortest_path(
            current, nearest_stop
        )

        total_distance += distance

        complete_route.extend(path[1:])

        sequence.append(nearest_stop)

        unvisited.remove(nearest_stop)

        current = nearest_stop

    return sequence, complete_route, total_distance


# ==========================================
# 4. DELIVERY TIME CALCULATION
# ==========================================

def calculate_delivery_time(
    total_distance,
    average_speed,
    number_of_stops,
    service_time
):

    if average_speed <= 0:
        raise ValueError("Average speed must be greater than zero.")

    driving_time = (
        total_distance / average_speed
    ) * 60

    total_service_time = (
        number_of_stops * service_time
    )

    total_time = driving_time + total_service_time

    return driving_time, total_service_time, total_time


# ==========================================
# 5. TEST PROGRAM
# ==========================================

if __name__ == "__main__":

    selected_stops = ["A", "B", "D"]

    sequence, route, distance = greedy_delivery(
        "Depot",
        selected_stops
    )

    driving, service, total = calculate_delivery_time(
        distance,
        30,
        len(selected_stops),
        5
    )

    print("SMART DELIVERY ROUTE OPTIMIZATION")
    print("----------------------------------")
    print("Delivery Sequence:", " -> ".join(sequence))
    print("Complete Road Route:", " -> ".join(route))
    print("Total Distance:", distance, "km")
    print("Driving Time:", driving, "minutes")
    print("Service Time:", service, "minutes")
    print("Estimated Total Time:", total, "minutes")