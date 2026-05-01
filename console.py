from controller import Controller
from input_handler import InputHandler
from parking_grid import ParkingGrid
from a_star_search import AStarSearch
from console_visualizer import ConsoleVisualizer

def print_separator(title=""):
    print("\n" + "="*60)
    if title:
        print(title.center(60))
    print("="*60)

def main():
    while True:
        print("\n" + "="*50)
        print("SMART PARKING SYSTEM - CONSOLE MODE")
        print("="*50)
        print("1. Run interactive console mode")
        print("2. Run automated test suite")
        print("3. Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            handler = InputHandler()
            params = handler.get_grid_params()
            
            rows = params['rows']
            cols = params['cols']
            gate = params['gate']
            occ = params['occupancy']
            num_cars = params.get('num_cars', 3)
            
            # Create parking grid
            parking_grid = ParkingGrid(rows, cols, gate, occ)
            
            print_separator("INITIAL PARKING GRID")
            visualizer = ConsoleVisualizer(parking_grid)
            visualizer.render()
            
            print_separator(f"ALLOCATING {num_cars} CAR(S)")
            
            # Manual allocation to show grid after each car
            ctrl = Controller.get_instance()
            ctrl.parking_grid = parking_grid
            ctrl.search_engine = AStarSearch(parking_grid)
            
            reserved_slots = set()
            all_paths = []
            allocated_spots = {}
            paths_per_car = []
            
            for car_idx in range(num_cars):
                print(f"\n{'='*40}")
                print(f"CAR {car_idx + 1}")
                print(f"{'='*40}")
                
                goal = ctrl.search_engine.search(gate, reserved_slots)
                if goal is None:
                    print(f"No free slot for Car {car_idx + 1}")
                    break
                
                path = ctrl.search_engine.reconstruct_path(goal)
                all_paths.append(path)
                paths_per_car.append(path)
                log_r = (goal.row - 1) // 2
                log_c = goal.col - 1
                car_label = f"P{car_idx + 1}"
                allocated_spots[(log_r, log_c)] = car_label
                reserved_slots.add((log_r, log_c))
                
                print(f"Allocated to: ({log_r}, {log_c})")
                print(f"Path cost: {len(path) - 1} moves")
                
                # Mark spot in grid
                parking_grid.grid[log_r][log_c] = car_label
                
                # Show updated grid after this car
                print(f"\nGrid after Car {car_idx + 1} parked:")
                temp_viz = ConsoleVisualizer(parking_grid, paths_per_car, allocated_spots)
                temp_viz.render()
            
            print_separator("FINAL SUMMARY")
            print(f"Total cars parked: {len(all_paths)}")
            for i, path in enumerate(all_paths):
                print(f"Car {i+1}: path length {len(path)-1} moves")
            
            input("\nPress Enter to return to menu...")
        
        elif choice == "2":
            print_separator("CORE A* ALGORITHM VALIDATION")
            
            test_cases = [
                {"rows": 5, "cols": 5, "gate": (1,0), "occ": 30, "name": "Basic 5x5 Grid"},
                {"rows": 7, "cols": 7, "gate": (1,0), "occ": 80, "name": "High Occupancy 7x7"},
                {"rows": 5, "cols": 5, "gate": (3,2), "occ": 30, "name": "Gate at Bottom Middle"},
            ]
            
            for i, test in enumerate(test_cases, 1):
                print(f"\n{'='*60}")
                print(f"TEST {i}: {test['name']}")
                print(f"Grid: {test['rows']}x{test['cols']}, Gate: {test['gate']}, Occupancy: {test['occ']}%")
                print('='*60)
                
                parking_grid = ParkingGrid(test['rows'], test['cols'], test['gate'], test['occ'])
                
                print("\nINITIAL GRID:")
                visualizer = ConsoleVisualizer(parking_grid)
                visualizer.render()
                
                searcher = AStarSearch(parking_grid)
                goal = searcher.search(test['gate'], set())
                
                print(f"\n--- SEARCH RESULT ---")
                if goal:
                    path = searcher.reconstruct_path(goal)
                    print(f"Path found to ({goal.row}, {goal.col})")
                    print(f"Path cost: {len(path)-1} moves")
                else:
                    print("No path found")
            
            print("\n" + "="*60)
            print("ALL TESTS COMPLETED")
            print("="*60)
            input("\nPress Enter to return to menu...")
        
        elif choice == "3":
            print("Exiting...")
            break
        
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()