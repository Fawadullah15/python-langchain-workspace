class Student:
	def __init__(self, id, name, age, gender, department, semester, courses, cgpa):
		self.student_id = id
		self.name = name
		self.age = age
		self.gender = gender
		self.department = department
		self.semester = semester
		self.courses = courses
		self.cgpa = cgpa

	def display_information(self):
		print(f"Student ID: {self.student_id}")
		print(f"Name: {self.name}")
		print(f"Age: {self.age}")
		print(f"Gender: {self.gender}")
		print(f"Department: {self.department}")
		print(f"Semester: {self.semester}")
		print(f"Courses: {(self.courses)}")
		print(f"CGPA: {self.cgpa}")


	def update_name(self, new_name):
		self.name = new_name

	def enroll_course():
		pass

	def drop_course():
		pass

	def add_marks():
		pass

	def calculate_average():
		pass

	def calculate_grade():
		pass
	

obj = Student(1, 'Fawadullah', 21, 'Male', 'CS', 4, 54, 3.53)
obj.update_name('Fawad')
obj.display_information()
		


class course:
	def __init__(self):
		