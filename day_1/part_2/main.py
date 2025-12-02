from password import Password

def main():
    pwd = Password()
    
    with open('input.txt', 'r') as f:
        for line in f:
            command = line.strip()
            if not command: 
                continue
            
            direction = command[0]  
            steps = int(command[1:])  
            
            if direction == 'R':
                pwd.move_right(steps)
            elif direction == 'L':
                pwd.move_left(steps)
            else:
                print(f"Warning: Invalid direction in command '{command}'")
    
    print(pwd.get_zero_count())

if __name__ == "__main__":
    main()
