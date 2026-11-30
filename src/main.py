import json

def calculate_sprint_burn_down(velocity, remaining_points):
    return velocity - remaining_points

def calculate_defect_yield(defects, total_points):
    return defects / total_points if total_points else 0

def calculate_ddr(defects, total_points):
    return defects / total_points if total_points else 0

def demo() -> dict:
    velocity = 100
    remaining_points = 30
    defects = 5
    total_points = 100
    
    return {
        "sprint_burn_down": calculate_sprint_burn_down(velocity, remaining_points),
        "defect_yield": calculate_defect_yield(defects, total_points),
        "ddr": calculate_ddr(defects, total_points)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
