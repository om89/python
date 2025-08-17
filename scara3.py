import math

# Define link lengths
l1 = 350.0  # length of first arm (horizontal) in mm
l2 = 350.0  # length of second arm (vertical) in mm

def wrap_angle(angle, min_angle, max_angle):
    """ Wrap angle to be within [min_angle, max_angle] range. """
    while angle < min_angle:
        angle += 360
    while angle > max_angle:
        angle -= 360
    return angle

def inverse_kinematics(x, y):
    """ Calculate the joint angles for the given x and y coordinates. """
    d = math.sqrt(x**2 + y**2)
    
    # Check if the point is reachable
    if d > (l1 + l2):
        raise ValueError("Point is unreachable")

    # Calculate theta2 using cosine law
    theta2 = math.acos((d**2 - l1**2 - l2**2) / (2 * l1 * l2))
    
    # Calculate theta1 using geometric relations
    theta1 = math.atan2(y, x) - math.atan2(l2 * math.sin(theta2), l1 + l2 * math.cos(theta2))

    # Convert radians to degrees
    theta1_deg = math.degrees(theta1)
    theta2_deg = math.degrees(theta2)-90

    # Wrap angles to specified limits
    theta1_deg = wrap_angle(theta1_deg, -45, 215)
    theta2_deg = wrap_angle(theta2_deg, -120, 120)

    return theta1_deg, theta2_deg

def process_coordinates(input_filename, output_filename):
    with open(input_filename, 'r') as infile, open(output_filename, 'a') as outfile:
        current_feedrate = None  # To store the current feedrate
        for line in infile:
            line = line.strip()  # Strip whitespace
            # Read the feed rate if specified
            if line.startswith("F"):
                current_feedrate = float(line[1:])  # Extract feed rate
            
            # Check for the specific format "X... Y..."
            if line.startswith("X") and "Y" in line:
                parts = line.split()
                x = None
                y = None
                for part in parts:
                    if part.startswith('X'):
                        x = float(part[1:]) +350 # Convert string to float
                    elif part.startswith('Y'):
                        y = float(part[1:]) +350 # Convert string to float
                
                if x is not None and y is not None:
                    try:
                        theta1, theta2 = inverse_kinematics(x, y)
                        if current_feedrate is not None:
                            output_line = f"X: {x}, Y: {y}, Feedrate: {current_feedrate} => Theta1: {theta1:.2f}°, Theta2: {theta2:.2f}°\n"
                        else:
                            output_line = f"X: {x}, Y: {y} => Theta1: {theta1:.2f}°, Theta2: {theta2:.2f}°\n"
                        outfile.write(output_line)
                    except ValueError as e:
                        output_line = f"Unreachable point X: {x}, Y: {y} => Error: {str(e)}\n"
                        outfile.write(output_line)

def main():
    print("Convert catersian XY to theta joint degree SCARA robot")
    input_filename = input("Enter the input file name (G-code): ")
    
    # Create the output filename by appending 'new' before the file extension
    if '.' in input_filename:
        base, ext = input_filename.rsplit('.', 1)
        output_filename = f"{base}new.{ext}"
    else:
        output_filename = f"{input_filename}new"  # If no extension, just append 'new'

    process_coordinates(input_filename, output_filename)
    print(f"Processed {input_filename} and saved results to {output_filename}.")

if __name__ == "__main__":
    main()
