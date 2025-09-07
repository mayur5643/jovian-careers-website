from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """Home page with company information and featured jobs"""
    return render_template('index.html')

@app.route('/jobs')
def jobs():
    """Jobs listing page"""
    jobs_data = [
        {
            'id': 1,
            'title': 'Software Engineer',
            'department': 'Engineering',
            'location': 'Remote',
            'type': 'Full-time',
            'description': 'Join our engineering team to build amazing products.'
        },
        {
            'id': 2,
            'title': 'Data Scientist',
            'department': 'Data Science',
            'location': 'San Francisco, CA',
            'type': 'Full-time',
            'description': 'Work with large datasets and machine learning models.'
        },
        {
            'id': 3,
            'title': 'Product Manager',
            'department': 'Product',
            'location': 'New York, NY',
            'type': 'Full-time',
            'description': 'Lead product strategy and development initiatives.'
        }
    ]
    return render_template('jobs.html', jobs=jobs_data)

@app.route('/jobs/<int:job_id>')
def job_detail(job_id):
    """Individual job detail page"""
    # In a real app, this would fetch from a database
    job_details = {
        1: {
            'title': 'Software Engineer',
            'department': 'Engineering',
            'location': 'Remote',
            'type': 'Full-time',
            'description': 'Join our engineering team to build amazing products.',
            'requirements': [
                '3+ years of software development experience',
                'Proficiency in Python, JavaScript, or similar languages',
                'Experience with web frameworks',
                'Strong problem-solving skills'
            ],
            'benefits': [
                'Competitive salary and equity',
                'Health, dental, and vision insurance',
                'Flexible work arrangements',
                'Professional development budget'
            ]
        },
        2: {
            'title': 'Data Scientist',
            'department': 'Data Science',
            'location': 'San Francisco, CA',
            'type': 'Full-time',
            'description': 'Work with large datasets and machine learning models.',
            'requirements': [
                'PhD or Masters in Data Science, Statistics, or related field',
                'Experience with Python, R, and SQL',
                'Machine learning and statistical modeling experience',
                'Strong analytical and communication skills'
            ],
            'benefits': [
                'Competitive salary and equity',
                'Health, dental, and vision insurance',
                'Relocation assistance',
                'Conference and training budget'
            ]
        },
        3: {
            'title': 'Product Manager',
            'department': 'Product',
            'location': 'New York, NY',
            'type': 'Full-time',
            'description': 'Lead product strategy and development initiatives.',
            'requirements': [
                '5+ years of product management experience',
                'Experience with agile development methodologies',
                'Strong analytical and strategic thinking skills',
                'Excellent communication and leadership abilities'
            ],
            'benefits': [
                'Competitive salary and equity',
                'Health, dental, and vision insurance',
                'Flexible PTO policy',
                'Stock options'
            ]
        }
    }
    
    job = job_details.get(job_id)
    if not job:
        return "Job not found", 404
    
    return render_template('job_detail.html', job=job, job_id=job_id)

@app.route('/about')
def about():
    """About company page"""
    return render_template('about.html')

if __name__ == '__main__':
    # Configure for Replit environment
    app.run(host='0.0.0.0', port=5000, debug=True)