import os
import argparse

def create_project_structure(base_path):
    """
    Create the necessary directories and files for the project.

    :param base_path: The base path where the project structure should be created.
    """
    project_dir = os.path.join(base_path, "output", "Simple Python File Manager")
    main_file_path = os.path.join(project_dir, "main.py")

    # Create the project directory structure
    if not os.path.exists(project_dir):
        os.makedirs(project_dir)

    # Create the main.py file if it doesn't exist
    if not os.path.isfile(main_file_path):
        with open(main_file_path, 'w') as main_file:
            main_file.write("# This is the main file for the Simple Python File Manager project.\n")
            main_file.write("\n")
            main_file.write("def main():\n")
            main_file.write("    print('Simple Python File Manager is running.')\n")
            main_file.write("\n")
            main_file.write("if __name__ == '__main__':\n")
            main_file.write("    main()\n")

    print(f"Project structure created at {project_dir}")
    print(f"Main file created at {main_file_path}")

def main():
    """
    Main function to parse arguments and create the project structure.
    """
    parser = argparse.ArgumentParser(description="Create project directories and files.")
    parser.add_argument('--path', type=str, help='The base path where the project structure should be created.', default=os.getcwd())

    args = parser.parse_args()

    create_project_structure(args.path)

if __name__ == "__main__":
    main()