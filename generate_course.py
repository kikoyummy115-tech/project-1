
from extension import db
from app.models.user import Course, Section, Content
from run import app

# ==========================================
# 1. MIS CURRICULUM
# ==========================================

CURRICULUM = [
    ("MIS Foundations", [
        "What is Management Information Systems?",
        "Data vs Information vs Knowledge",
        "The Three Components of an Information System",
        "People, Processes and Technology",
        "How Businesses Use Information",
        "Types of Information Systems",
        "Transaction Processing Systems",
        "Management Information Systems",
        "Decision Support Systems",
        "How MIS Creates Business Value",
    ]),

    ("Business Processes", [
        "What is a Business Process?",
        "Understanding Business Workflows",
        "Input, Process and Output",
        "Business Process Mapping",
        "Process Automation",
        "Inventory Management Processes",
        "Sales and Order Management",
        "Customer Service Processes",
        "Business Rules and Validation",
        "Measuring Business Performance",
    ]),

    ("Data Management", [
        "What is a Database?",
        "Tables, Rows and Columns",
        "Primary Keys and Foreign Keys",
        "Understanding Relationships",
        "One-to-One Relationships",
        "One-to-Many Relationships",
        "Many-to-Many Relationships",
        "Database Normalization",
        "SQL Queries and Filtering",
        "Database Transactions and Integrity",
    ]),

    ("Systems Analysis", [
        "What is Systems Analysis?",
        "Identifying Business Problems",
        "Understanding Stakeholders",
        "Gathering Requirements",
        "Functional Requirements",
        "Non-Functional Requirements",
        "Use Case Diagrams",
        "Entity Relationship Diagrams",
        "Data Flow Diagrams",
        "Testing and System Validation",
    ]),

    ("Software and Architecture", [
        "How Software Systems Work",
        "Frontend and Backend Architecture",
        "Understanding APIs",
        "HTTP Requests and Responses",
        "Monolithic Architecture",
        "Microservices Architecture",
        "Authentication and Authorization",
        "File Upload and Storage Systems",
        "Real-Time Systems and WebSockets",
        "Designing Maintainable Applications",
    ]),

    ("Networking and Infrastructure", [
        "Computer Networks Fundamentals",
        "Understanding IP Addresses",
        "DNS and Domain Names",
        "Client and Server Communication",
        "HTTP and HTTPS",
        "Servers and Hosting",
        "Cloud Computing Fundamentals",
        "Docker and Containers",
        "Network Security",
        "Backup and Disaster Recovery",
    ]),

    ("Business Intelligence", [
        "What is Business Intelligence?",
        "Operational vs Analytical Data",
        "Understanding Business Metrics",
        "KPIs and Performance Indicators",
        "Data Collection and Cleaning",
        "Data Warehousing",
        "ETL and Data Pipelines",
        "Data Visualization",
        "Business Dashboards",
        "Making Decisions with Data",
    ]),

    ("Enterprise Systems", [
        "Introduction to Enterprise Systems",
        "Enterprise Resource Planning",
        "Customer Relationship Management",
        "Supply Chain Management",
        "Human Resource Management Systems",
        "Accounting Information Systems",
        "Point of Sale Systems",
        "Enterprise Database Integration",
        "Cross-Department Data Sharing",
        "Enterprise System Implementation",
    ]),

    ("Digital Transformation", [
        "Understanding Digital Transformation",
        "E-Commerce Information Systems",
        "Online Payment Systems",
        "Digital Marketing Systems",
        "Artificial Intelligence in Business",
        "Machine Learning for Business",
        "Automation and Workflow Systems",
        "Cloud-Based Business Applications",
        "Cybersecurity and Business Risk",
        "The Future of Digital Business",
    ]),

    ("MIS Projects and Strategy", [
        "MIS Strategic Planning",
        "IT Investment and Business Value",
        "Build vs Buy Decisions",
        "System Development Life Cycle",
        "Agile Project Management",
        "Project Risk Management",
        "Information System Governance",
        "Measuring System Success",
        "Designing a Complete MIS Project",
        "Final Project: Build a Business Information System",
    ]),
]


# ==========================================
# 2. OPTIONAL IMAGE LIBRARY
# ==========================================

# Add your Cloudinary image URLs and public IDs here.
# Missing images will remain NULL.

IMAGE_LIBRARY = {
    # "What is a Database?": {
    #     "image_url": "https://example.com/database.png",
    #     "public_id": "mis/database"
    # }
}


# ==========================================
# 3. CONTENT GENERATOR
# ==========================================

def generate_content(topic, module, section_number):

    return [
        {
            "type": "Goal",
            "title": f"Your learning goal: {topic}",
            "icon": "🎯",
            "icon_text": "Learning Goal",
            "objective": f"Understand {topic} and explain why it matters in a real business.",
            "description": (
                f"In this lesson, you will learn {topic}.\n\n"
                f"By the end, you should be able to explain the concept, "
                f"identify when a business needs it, and apply it to a "
                f"Management Information System.\n\n"
                f"Do not memorize definitions only. Learn to recognize "
                f"the problem this concept solves."
            ),
        },

        {
            "type": "Idea",
            "title": f"The core idea behind {topic}",
            "icon": "💡",
            "icon_text": "Core Idea",
            "objective": "Understand one fundamental mental model.",
            "description": (
                f"The central idea of {topic} is to solve a business problem "
                f"through a structured way of thinking.\n\n"
                f"Ask yourself three questions:\n"
                f"1. What problem exists?\n"
                f"2. What information is needed?\n"
                f"3. How can a system produce a useful result?\n\n"
                f"Think of this as a reusable mental model. "
                f"The same reasoning can be applied to hospitals, "
                f"schools, banks, shops and government organizations."
            ),
        },

        {
            "type": "Visual",
            "title": f"Visualize: {topic}",
            "icon": "📊",
            "icon_text": "Visual Model",
            "objective": "Convert an abstract concept into a visual model.",
            "description": (
                f"Think about the business system as a flow:\n\n"
                f"BUSINESS PROBLEM\n"
                f"       ↓\n"
                f"INFORMATION INPUT\n"
                f"       ↓\n"
                f"SYSTEM PROCESS\n"
                f"       ↓\n"
                f"USEFUL OUTPUT\n"
                f"       ↓\n"
                f"BUSINESS DECISION\n\n"
                f"Apply this flow to {topic}.\n\n"
                f"Draw your own diagram. Label every input, process "
                f"and output. If you cannot draw the concept, "
                f"you probably do not fully understand it yet."
            ),
        },

        {
            "type": "Example",
            "title": f"Real-world example: {topic}",
            "icon": "🏢",
            "icon_text": "Business Example",
            "objective": "Connect the concept to an actual organization.",
            "description": (
                f"Imagine a Cambodian university.\n\n"
                f"The university has students, teachers, courses, "
                f"payments and examination records.\n\n"
                f"Consider how {topic} could help the university "
                f"organize information, reduce manual work, "
                f"prevent mistakes and support management decisions.\n\n"
                f"Think about how the same concept would work in "
                f"a hospital, bank or supermarket.\n\n"
                f"Your task: identify the business problem, the "
                f"information required and the expected result."
            ),
        },

        {
            "type": "Experiment",
            "title": f"Experiment with Python: {topic}",
            "icon": "🐍",
            "icon_text": "Python Experiment",
            "objective": "Practice turning business logic into executable code.",
            "description": (
                f"Create a small Python simulation for {topic}.\n\n"
                f"Start with business data:\n\n"
                f"```python\n"
                f"records = [\n"
                f'    {{"name": "Student A", "status": "active"}},\n'
                f'    {{"name": "Student B", "status": "inactive"}},\n'
                f'    {{"name": "Student C", "status": "active"}},\n'
                f"]\n\n"
                f"active_records = [\n"
                f'    record for record in records\n'
                f'    if record["status"] == "active"\n'
                f"]\n\n"
                f"print(active_records)\n"
                f"```\n\n"
                f"Experiment:\n"
                f"1. Add five more records.\n"
                f"2. Change their status.\n"
                f"3. Count active records.\n"
                f"4. Calculate a useful business metric.\n\n"
                f"Reflection: How could this logic become part "
                f"of a real information system?"
            ),
        },

        {
            "type": "Experiment",
            "title": f"Experiment with SQL: {topic}",
            "icon": "🗄️",
            "icon_text": "SQL Experiment",
            "objective": "Understand how a database stores and retrieves business information.",
            "description": (
                f"Create a small SQL experiment related to {topic}.\n\n"
                f"```sql\n"
                f"CREATE TABLE mis_records (\n"
                f"    id INTEGER PRIMARY KEY,\n"
                f"    name VARCHAR(100) NOT NULL,\n"
                f"    status VARCHAR(30) NOT NULL\n"
                f");\n\n"
                f"INSERT INTO mis_records (id, name, status)\n"
                f"VALUES\n"
                f"    (1, 'Record A', 'active'),\n"
                f"    (2, 'Record B', 'inactive'),\n"
                f"    (3, 'Record C', 'active');\n\n"
                f"SELECT * FROM mis_records\n"
                f"WHERE status = 'active';\n"
                f"```\n\n"
                f"Experiment:\n"
                f"1. Insert additional records.\n"
                f"2. Filter records using WHERE.\n"
                f"3. Count records using COUNT().\n"
                f"4. Group records using GROUP BY.\n\n"
                f"Reflection: Why is a database more useful than "
                f"keeping important business information in scattered files?"
            ),
        },

        {
            "type": "Challenge",
            "title": f"Solve a business problem: {topic}",
            "icon": "🧩",
            "icon_text": "MIS Challenge",
            "objective": "Apply the lesson to a new business scenario.",
            "description": (
                f"Scenario:\n\n"
                f"A growing Cambodian business is struggling with "
                f"manual operations, inconsistent information "
                f"and delayed management decisions.\n\n"
                f"Your challenge:\n"
                f"1. Identify the actual business problem.\n"
                f"2. Identify the people involved.\n"
                f"3. Determine what information is required.\n"
                f"4. Design a solution using {topic}.\n"
                f"5. Explain how you would measure success.\n\n"
                f"Bonus: Think about how the solution would work "
                f"if the business grew from 10 customers to 10,000."
            ),
        },

        {
            "type": "Summary",
            "title": f"Remember: {topic}",
            "icon": "📝",
            "icon_text": "Key Takeaways",
            "objective": "Consolidate the concept into a reusable principle.",
            "description": (
                f"Remember these principles:\n\n"
                f"1. Understand the business problem before "
                f"building a technical solution.\n\n"
                f"2. Information should help people make better decisions.\n\n"
                f"3. A good system should improve accuracy, "
                f"efficiency and reliability.\n\n"
                f"4. Always connect technology to business value.\n\n"
                f"Final reflection:\n"
                f"Can you explain {topic} to someone without "
                f"using complicated technical terminology?\n\n"
                f"If yes, try applying it to a completely different industry."
            ),
        },
    ]


# ==========================================
# 4. SEED COURSE
# ==========================================

def seed_mis_course():

    course_title = "Management Information Systems (MIS)"

    course = Course.query.filter_by(
        title=course_title
    ).first()

    if course is None:
        course = Course(
            title=course_title,
            description=(
                "A practical and comprehensive Management Information "
                "Systems course. Learn how organizations use people, "
                "processes, data and technology to solve business "
                "problems and make better decisions.\n\n"
                "The course combines business concepts, systems analysis, "
                "Python, SQL, databases, software architecture, "
                "data analytics and real-world projects."
            ),
        )

        db.session.add(course)
        db.session.flush()

    # ======================================
    # 5. CREATE 100 SECTIONS
    # ======================================

    section_number = 0

    for module_name, topics in CURRICULUM:

        for topic in topics:

            section_number += 1

            section = Section.query.filter_by(
                course_id=course.id,
                title=topic
            ).first()

            if section is None:
                section = Section(
                    title=topic,
                    course_id=course.id,
                )

                db.session.add(section)
                db.session.flush()

            # ==================================
            # 6. CREATE CONTENT FOR EACH SECTION
            # ==================================

            content_items = generate_content(
                topic,
                module_name,
                section_number
            )

            for index, item in enumerate(content_items, start=1):

                existing_content = Content.query.filter_by(
                    section_id=section.id,
                    number=index
                ).first()

                # Do not duplicate existing records.
                if existing_content:
                    continue

                image = IMAGE_LIBRARY.get(topic, {})

                content = Content(
                    title=item["title"],
                    high_light=item["type"],
                    objective=item["objective"],
                    description=item["description"],

                    icon=item["icon"],
                    icon_text=item["icon_text"],

                    number=index,

                    section_id=section.id,

                    image_url=image.get("image_url"),
                    public_id=image.get("public_id"),
                )

                db.session.add(content)

    db.session.commit()

    print("MIS course seeded successfully!")
    print(f"Course: {course.title}")
    print(f"Sections: {section_number}")

    total_contents = Content.query.join(
        Section
    ).filter(
        Section.course_id == course.id
    ).count()

    print(f"Total content records: {total_contents}")


# ==========================================
# 7. RUN
# ==========================================

if __name__ == "__main__":

    with app.app_context():
        seed_mis_course()
