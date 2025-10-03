# scripts/report_generator.py
import json
import os

def generate_dashboard():
    static_path = 'reports/static_report.json'
    ai_path = 'reports/ai_review_report.json'
    static_results = {}
    ai_results = {}
    if os.path.exists(static_path):
        with open(static_path) as f:
            static_results = json.load(f)
    if os.path.exists(ai_path):
        with open(ai_path) as f:
            try:
                ai_results = json.load(f)
            except Exception:
                ai_results = {'raw': open(ai_path).read()}

    with open('final_report.md', 'w') as f:
        f.write('# Code Review Report\n\n')
        f.write('## Static Analysis Results\n\n')
        f.write('```json\n')
        f.write(json.dumps(static_results, indent=2))
        f.write('\n```\n\n')
        f.write('## AI Review Feedback\n\n')
        f.write('```json\n')
        f.write(json.dumps(ai_results, indent=2))
        f.write('\n```\n')
    print('📊 Final report generated: final_report.md')

if __name__ == '__main__':
    generate_dashboard()
