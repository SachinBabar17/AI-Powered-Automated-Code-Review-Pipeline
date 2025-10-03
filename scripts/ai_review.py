# scripts/ai_review.py
import openai
import sys
import os
import yaml
import json

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
if not OPENAI_API_KEY:
    print('ERROR: OPENAI_API_KEY not set in environment. AI review will be skipped.')
else:
    openai.api_key = OPENAI_API_KEY

def load_standards(path='configs/company_standards.yml'):
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def read_code(file_path):
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except Exception as e:
        return ''

def build_prompt(code, standards):
    std_text = json.dumps(standards, indent=2)
    prompt = f"""You are a senior Python engineer and code reviewer.
Review the following Python code against these company standards:\n{std_text}\n
Provide:
- A short summary (1-2 lines)
- Style issues (PEP8, naming, formatting)
- Security issues (Bandit-like checks)
- Missing logging/exception handling
- Optimization suggestions
- Specific fixes (line-level suggestions if possible)
Return the response as a JSON with fields: summary, issues (list), suggestions (list).
Code:\n{code}
"""
    return prompt

def call_openai(prompt):
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-4o-mini',
            messages=[{'role':'user','content':prompt}],
            max_tokens=800,
            temperature=0.0
        )
        return resp.choices[0].message['content']
    except Exception as e:
        return json.dumps({'error': str(e)})

def run_ai_review(target_file):
    standards = load_standards()
    code = read_code(target_file)
    prompt = build_prompt(code, standards)
    ai_response = call_openai(prompt)
    # Save response
    os.makedirs('reports', exist_ok=True)
    out_path = os.path.join('reports', 'ai_review_report.json')
    try:
        # try to parse if JSON-like returned
        parsed = None
        try:
            parsed = json.loads(ai_response)
        except Exception:
            parsed = {'raw': ai_response}
        with open(out_path, 'w') as f:
            json.dump(parsed, f, indent=2)
    except Exception as e:
        with open(out_path, 'w') as f:
            f.write(ai_response)
    print('🤖 AI review completed. Results saved in', out_path)

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else 'scripts/static_analysis.py'
    run_ai_review(target)
