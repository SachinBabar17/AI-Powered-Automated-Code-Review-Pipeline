# scripts/static_analysis.py
import subprocess
import json
import glob
import os

def run_command(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr

def run_static_checks():
    results = {}
    # Collect python files
    py_files = ' '.join(glob.glob('**/*.py', recursive=True))
    # Run pylint (may require pylintrc adjustments for large repos)
    try:
        pylint_cmd = f'pylint {py_files} --output-format=json'
        results['pylint'] = run_command(pylint_cmd)
    except Exception as e:
        results['pylint'] = str(e)

    try:
        results['flake8'] = run_command('flake8 --format=default || true')
    except Exception as e:
        results['flake8'] = str(e)

    try:
        results['bandit'] = run_command('bandit -r . -f json || true')
    except Exception as e:
        results['bandit'] = str(e)

    # Save results
    os.makedirs('reports', exist_ok=True)
    with open('reports/static_report.json', 'w') as f:
        json.dump(results, f, indent=2)
    print('✅ Static analysis completed. Results saved in reports/static_report.json')

if __name__ == '__main__':
    run_static_checks()
