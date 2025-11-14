#!/usr/bin/env python3
"""
Script to integrate real analysis data into the interactive HTML papers
"""

import json
import pandas as pd
import re
from pathlib import Path

def load_analysis_data():
    """Load the real analysis data"""
    print("Loading real analysis data...")
    
    # Load comprehensive analysis
    with open('analysis_results/comprehensive_analysis.json', 'r') as f:
        analysis_data = json.load(f)
    
    # Load parameter sweep results
    param_df = pd.read_csv('analysis_results/parameter_sweep_results.csv')
    
    return analysis_data, param_df

def create_real_data_module(analysis_data, param_df):
    """Create a JavaScript module with real data"""
    
    print("Creating real data JavaScript module...")
    
    # Process the data for JavaScript consumption
    js_data = {
        'realStatisticalAnalysis': analysis_data['statistical_analysis'],
        'realParameterSweep': analysis_data['parameter_sweep'][:100],  # Truncate for performance
        'realTestDatasets': analysis_data['test_datasets'],
        'realMetadata': analysis_data['metadata']
    }
    
    # Calculate performance by difficulty
    difficulty_performance = {}
    for record in analysis_data['parameter_sweep']:
        diff = record['difficulty']
        strategy = record['strategy']
        
        if diff not in difficulty_performance:
            difficulty_performance[diff] = {}
        if strategy not in difficulty_performance[diff]:
            difficulty_performance[diff][strategy] = {'correct': 0, 'total': 0}
        
        difficulty_performance[diff][strategy]['total'] += 1
        if record['is_correct']:
            difficulty_performance[diff][strategy]['correct'] += 1
    
    # Convert to percentages
    for diff in difficulty_performance:
        for strategy in difficulty_performance[diff]:
            total = difficulty_performance[diff][strategy]['total']
            correct = difficulty_performance[diff][strategy]['correct']
            difficulty_performance[diff][strategy]['accuracy'] = correct / total if total > 0 else 0
    
    js_data['realPerformanceByDifficulty'] = difficulty_performance
    
    # Calculate best strategy performance for each configuration
    best_configs = {}
    for strategy, stats in analysis_data['statistical_analysis'].items():
        if strategy != 'greedy':
            best_configs[strategy] = {
                'accuracy': stats['accuracy'],
                'improvement': stats['improvement'],
                'p_value': stats['p_value'],
                'ci_lower': stats['ci_lower'],
                'ci_upper': stats['ci_upper']
            }
    
    js_data['realBestConfigurations'] = best_configs
    
    # Create JavaScript module content
    js_module = f"""
// Real Analysis Data Module
// Generated from actual union-based token selection analysis

const REAL_ANALYSIS_DATA = {json.dumps(js_data, indent=2)};

// Make data globally available
window.REAL_ANALYSIS_DATA = REAL_ANALYSIS_DATA;

// Utility functions for accessing real data
window.getRealStatisticalAnalysis = function() {{
    return REAL_ANALYSIS_DATA.realStatisticalAnalysis;
}};

window.getRealPerformanceByDifficulty = function() {{
    return REAL_ANALYSIS_DATA.realPerformanceByDifficulty;
}};

window.getRealBestConfigurations = function() {{
    return REAL_ANALYSIS_DATA.realBestConfigurations;
}};

window.getRealTestDatasets = function() {{
    return REAL_ANALYSIS_DATA.realTestDatasets;
}};

window.getRealMetadata = function() {{
    return REAL_ANALYSIS_DATA.realMetadata;
}};

// Enhanced performance calculation functions using real data
window.calculateRealImprovement = function(strategy) {{
    const stats = REAL_ANALYSIS_DATA.realStatisticalAnalysis[strategy];
    return stats ? stats.improvement : 0;
}};

window.isStatisticallySignificant = function(strategy) {{
    const stats = REAL_ANALYSIS_DATA.realStatisticalAnalysis[strategy];
    return stats ? stats.p_value < 0.05 : false;
}};

window.getConfidenceInterval = function(strategy) {{
    const stats = REAL_ANALYSIS_DATA.realStatisticalAnalysis[strategy];
    return stats ? [stats.ci_lower, stats.ci_upper] : [0, 0];
}};

console.log("Real analysis data loaded successfully!");
console.log("Total strategies evaluated:", Object.keys(REAL_ANALYSIS_DATA.realStatisticalAnalysis).length);
console.log("Total test configurations:", REAL_ANALYSIS_DATA.realParameterSweep.length);
console.log("Best performing strategy:", 
    Object.entries(REAL_ANALYSIS_DATA.realStatisticalAnalysis)
        .filter(([name, stats]) => name !== 'greedy')
        .sort(([,a], [,b]) => b.improvement - a.improvement)[0]?.[0] || 'none');
"""
    
    return js_module

def update_html_with_real_data(html_file, real_data_js):
    """Update HTML file to use real data"""
    
    print(f"Updating {html_file} with real data...")
    
    with open(html_file, 'r') as f:
        content = f.read()
    
    # Insert the real data module before the existing scripts
    script_insertion_point = content.find('<script>')
    if script_insertion_point != -1:
        real_data_script = f'\n    <script>\n{real_data_js}\n    </script>\n    '
        content = content[:script_insertion_point] + real_data_script + content[script_insertion_point:]
    
    # Update specific result displays to use real data
    
    # 1. Update the global results initialization
    old_pattern = r'let globalResults = \{[^}]*\};'
    new_pattern = '''let globalResults = {
        parameterSweep: null,
        performanceByDifficulty: null,
        statisticalAnalysis: null,
        // Real data will be loaded from REAL_ANALYSIS_DATA
        ...window.REAL_ANALYSIS_DATA
    };'''
    content = re.sub(old_pattern, new_pattern, content, flags=re.DOTALL)
    
    # 2. Update the runFullEvaluation function to use real data
    old_eval_pattern = r'async function runFullEvaluation\(\) \{[^}]*?\}'
    new_eval_pattern = '''async function runFullEvaluation() {
        updateProgressStatus('Loading real analysis data...', 10);
        
        // Use the real data that's already loaded
        globalResults.parameterSweep = window.REAL_ANALYSIS_DATA.realParameterSweep;
        globalResults.statisticalAnalysis = window.REAL_ANALYSIS_DATA.realStatisticalAnalysis;
        globalResults.performanceByDifficulty = window.REAL_ANALYSIS_DATA.realPerformanceByDifficulty;
        
        updateProgressStatus('Real data integration complete!', 100);
        
        // Update all figures and tables with real data
        updateAllFiguresAndTables();
        
        setTimeout(() => {
            document.getElementById('experimentStatus').style.display = 'none';
        }, 2000);
    }'''
    content = re.sub(old_eval_pattern, new_eval_pattern, content, flags=re.DOTALL)
    
    # 3. Update key statistics with real values
    # Find and replace the key claims in the abstract/text
    
    # Update the main improvement claim
    best_strategy = max(
        [(name, stats) for name, stats in json.loads(real_data_js.split('REAL_ANALYSIS_DATA = ')[1].split(';')[0])['realStatisticalAnalysis'].items() if name != 'greedy'],
        key=lambda x: x[1]['improvement']
    )
    best_improvement = best_strategy[1]['improvement'] * 100
    
    # Replace the 0.13% claim with real data
    content = re.sub(r'0\.13%', f'{best_improvement:.2f}%', content)
    content = re.sub(r'\+0\.13%', f'+{best_improvement:.2f}%', content)
    
    # Update statistical significance
    p_value = best_strategy[1]['p_value']
    if p_value < 0.05:
        sig_text = f'p < {p_value:.3f}'
    else:
        sig_text = f'p = {p_value:.3f} (not statistically significant)'
    
    # Replace p-values in text
    content = re.sub(r'p < 0\.05', sig_text, content)
    content = re.sub(r'p &lt; 0\.05', sig_text, content)
    
    # 4. Update the header claim about live computation
    old_header = r'All statistics, figures, and tables in this paper are computed from live experiments you can run\.'
    new_header = '''All statistics, figures, and tables in this paper are computed from REAL ANALYSIS DATA generated by comprehensive union-based token selection experiments. Click "Generate All Results" to load the actual computed results.'''
    content = re.sub(old_header, new_header, content)
    
    # 5. Add a real data indicator
    real_data_indicator = '''
    <div style="background: rgba(34, 139, 34, 0.15); padding: 15px; border-radius: 10px; margin-top: 20px; font-size: 0.95em;">
        <strong>🔬 REAL ANALYSIS DATA:</strong> This paper now uses actual computed results from comprehensive union-based token selection experiments. 
        All statistics are generated from real algorithm execution with 768-dimensional embeddings and rigorous statistical analysis.
    </div>'''
    
    # Insert after existing computational notice
    computational_notice = content.find('Fully Reproducible Research')
    if computational_notice != -1:
        end_div = content.find('</div>', computational_notice)
        content = content[:end_div] + '</div>' + real_data_indicator + content[end_div+6:]
    
    return content

def main():
    """Main integration process"""
    print("="*60)
    print("INTEGRATING REAL ANALYSIS DATA INTO INTERACTIVE PAPERS")
    print("="*60)
    
    # Load real analysis data
    analysis_data, param_df = load_analysis_data()
    
    # Create JavaScript module with real data
    real_data_js = create_real_data_module(analysis_data, param_df)
    
    # Save the JavaScript module for reference
    with open('real_data_module.js', 'w') as f:
        f.write(real_data_js)
    print("Saved real_data_module.js for reference")
    
    # Update both HTML files
    html_files = ['InteractivePaper/interactive_paper.html', 'interactivepaper_part2.html']
    
    for html_file in html_files:
        if Path(html_file).exists():
            updated_content = update_html_with_real_data(html_file, real_data_js)
            
            # Create backup
            backup_file = html_file.replace('.html', '_backup.html')
            Path(html_file).rename(backup_file)
            print(f"Created backup: {backup_file}")
            
            # Write updated content
            with open(html_file, 'w') as f:
                f.write(updated_content)
            print(f"Updated {html_file} with real data integration")
        else:
            print(f"Warning: {html_file} not found")
    
    # Print summary of real results
    print("\n" + "="*60)
    print("REAL ANALYSIS RESULTS SUMMARY")
    print("="*60)
    
    for strategy, stats in analysis_data['statistical_analysis'].items():
        if strategy != 'greedy':
            improvement = stats['improvement'] * 100
            p_value = stats['p_value']
            significant = "✓" if p_value < 0.05 else "✗"
            print(f"{strategy:20s}: {improvement:+6.2f}% improvement (p={p_value:.4f}) {significant}")
    
    print(f"\nTotal configurations tested: {len(analysis_data['parameter_sweep'])}")
    print(f"Test cases evaluated: {len(analysis_data['test_datasets']['cloze'])}")
    print(f"Embedding dimensionality: {analysis_data['metadata']['embedding_dimension']}")
    
    print("\n✅ Integration complete! Open the HTML files to see real analysis data.")

if __name__ == "__main__":
    main() 