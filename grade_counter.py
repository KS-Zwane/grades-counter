# A class to represent the concept of counting grades

class GradeCounter:
    
    def __init__(self, grades):
        self.grades = grades

    # This method counts how many grades exceed a given threshold
    def count_above_threshold(self, threshold=8.0):
        return sum(grade > threshold for grade in self.grades)


if __name__ == "__main__":

    # List of sample grades
    grades = [8.5, 7.9, 6.8, 8.2, 9.0, 6.3, 8.4]

    counter = GradeCounter(grades)

    count = counter.count_above_threshold()

    print(f"Number of grades above 8.0: {count}")
