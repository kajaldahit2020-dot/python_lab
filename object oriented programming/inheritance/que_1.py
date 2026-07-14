# Create a class Employee that has:
# 	attributes: name, dob, age, salary, skill_sets.
# Create class Developer inheriting Employee that has:
# 	Additional  attribute: github_link, is_fullstack.
# 	method: show_profile that returns {name} has skills: s1, s2. Git: {git_link}.
# Create class HR inheriting Employee that has:
# 	Additional  attribute: is_manager, onboard_rate.
# 	method: show_profile that returns {name} has skills: s1, s2. Onboard rate: {rate}.
# 5 developers and 2 HR joined the company. Create objects for them with random attribute.
# Create list developers_list with all developer objects and list hr_list with all HR objects.
# Loop through developers_list to display developer's name with both Python and Git skill.
class Employee:
    def __init__(self, name, dob, age, salary, skill_sets):
        self.name = name
        self.dob = dob
        self.age = age
        self.salary = salary
        self.skill_sets = skill_sets


class Developer(Employee):
    def __init__(self, name, dob, age, salary, skill_sets, github_link, is_fullstack):
        super().__init__(name, dob, age, salary, skill_sets)
        self.github_link = github_link
        self.is_fullstack = is_fullstack

    def show_profile(self):
        return(self.name, "has skills:", self.skill_sets, "Git:", self.github_link)


class HR(Employee):
    def __init__(self, name, dob, age, salary, skill_sets, is_manager, onboard_rate):
        super().__init__(name, dob, age, salary, skill_sets)
        self.is_manager = is_manager
        self.onboard_rate = onboard_rate

    def show_profile(self):
        print(self.name, "has skills:", self.skill_sets, "Onboard rate:", self.onboard_rate)


d1 = Developer("Ram", "2000-01-01", 25, 50000, ["Python", "Git"], "github.com/Ram", True)
d2 = Developer("Hari", "1999-02-10", 26, 55000, ["Java", "Git"], "github.com/Hari", False)
d3 = Developer("Sita", "2001-03-15", 24, 60000, ["Python", "Django"], "github.com/Sita", True)
d4 = Developer("Gita", "2000-04-20", 25, 65000, ["C++", "Python"], "github.com/Gita", False)
d5 = Developer("Shyam", "1998-05-25", 27, 70000, ["Python", "Git"], "github.com/Shyam", True)


h1 = HR("Rita", "1997-06-10", 28, 45000, ["Communication", "Management"], True, 90)
h2 = HR("Mina", "1996-07-12", 29, 48000, ["Recruitment", "Management"], False, 85)


developers_list = [d1, d2, d3, d4, d5]
hr_list = [h1, h2]


print("Developer Profiles")
for dev in developers_list:
    dev.show_profile()

print("HR Profiles")
for hr in hr_list:
    hr.show_profile()


print("Developers with Python and Git skills")
for dev in developers_list:
    if "Python" in dev.skill_sets and "Git" in dev.skill_sets:
        print(dev.name)
