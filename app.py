from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 

# Portfolio data
PORTFOLIO_DATA = {
    'personal_info': {
        'name': 'Eric John B. Lobo',
        'title': 'Aspiring IT Professional',
        'location': 'Sirao, Cebu City, Philippines',
        'phone': '0906 212 8299',
        'email': 'ericjohn12344@gmail.com',
        'facebook': 'Eric John',
        'github': '#'
    },
    'about': '''I am an aspiring IT professional driven by innovation and real-world problem solving. 
    I aim to contribute meaningfully in the field of Information Technology by developing smart, practical, 
    and impactful solutions. I enjoy working with teams where creativity, collaboration, and continuous 
    learning are encouraged. Currently, I am enhancing my expertise in programming, system development, 
    and technology-driven design.''',
    'education': [
        {
            'institution': 'University of Cebu -- Main Campus',
            'degree': 'Bachelor of Science in Information Technology',
            'period': '2022 -- Present',
            'location': 'Sanciangko St., Cebu City, Philippines'
        },
        {
            'institution': 'Sirao Integrated School',
            'degree': 'Junior High School & Senior High School',
            'period': '2016 -- 2022',
            'location': ''
        },
        {
            'institution': 'Sirao Integrated School',
            'degree': 'Elementary',
            'period': '2010 -- 2016',
            'location': ''
        }
    ],
    'skills': [
        'PHP', 'MySQL', 'Flask', 'Python',
        'Microsoft Office (Word, Excel, PowerPoint)',
        'Team Collaboration & Communication',
        'Critical Thinking', 'Leadership', 'Problem Solving'
    ],
    'projects': [
        {
            'name': 'AquaSolar',
            'subtitle': 'Smart Water Management System Powered by Solar Energy',
            'description': 'A research and capstone project focused on improving water management through IoT and renewable energy.',
            'features': [
                'Solar-powered water monitoring system',
                'Real-time leak detection',
                'Automatic pump control (on/off)',
                'Mobile/web dashboard for monitoring',
                'Helps households reduce water wastage and improve safety'
            ]
        },
        {
            'name': 'TulongBarangAI',
            'subtitle': 'Barangay Management System',
            'description': 'An AI-powered barangay management system that assists officials in:',
            'features': [
                'Document scanning and automated support',
                'Organized resident records',
                'Efficient complaint handling',
                'Resource and process management'
            ]
        },
        {
            'name': 'GIGaHIRE',
            'subtitle': 'Hiring and Gig-Matching Platform',
            'description': 'A simple hiring and gig-matching platform connecting job seekers to local gig opportunities.',
            'features': [
                'Applicant and employer modules',
                'Job posting and matching mechanism',
                'Built with PHP and MySQL'
            ]
        },
        {
            'name': 'AthleTA!',
            'subtitle': 'Athlete Recruitment Platform',
            'description': 'A web application that connects aspiring athletes to coaches and teams.',
            'features': [
                'Profile system for athletes',
                'Search and filter functions for coaches',
                'Community-driven opportunity sharing'
            ]
        },
        {
            'name': 'Lab Sit-in Monitoring System',
            'subtitle': 'PHP-Based Monitoring System',
            'description': 'A system for monitoring laboratory usage and student sit-ins.',
            'features': [
                'Admin dashboard',
                'Student logging and monitoring',
                'Real-time tracking of lab occupancy'
            ]
        }
    ]
}

@app.route('/')
def home():
    return render_template('index.html', data=PORTFOLIO_DATA)

@app.route('/contact', methods=['POST'])
def contact():
    data = request.get_json()
    # In a real application, you would send an email or store the message
    return jsonify({'status': 'success', 'message': 'Thank you for your message! I will get back to you soon.'})

if __name__ == '__main__':
    app.run(debug=True)