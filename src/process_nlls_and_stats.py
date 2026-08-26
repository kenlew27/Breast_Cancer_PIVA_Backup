import os
import json
import numpy as np
from scipy.stats import wilcoxon

def main():
    nlls_path = '../results/nlls_subset_results.json'
    detailed_path = '../results/evaluation_detailed.json'
    
    if not os.path.exists(nlls_path):
        print(f'File not found: {nlls_path}')
        return
        
    with open(nlls_path, 'r') as f:
        nlls_data = json.load(f)
        
    noise_levels = [0.02, 0.05, 0.1, 0.2]
    
    # 1. Compute means and stds for NLLS
    for metric, m_dict in nlls_data['nlls'].items():
        m_dict['mean'] = []
        m_dict['std'] = []
        for nl in noise_levels:
            vals = [v for v in m_dict['per_patient'][str(nl)] if v is not None]
            if len(vals) == len(m_dict['per_patient'][str(nl)]):
                m_dict['mean'].append(float(np.mean(vals)))
                m_dict['std'].append(float(np.std(vals)))
            else:
                m_dict['mean'].append(float(np.mean(vals)) if vals else None)
                m_dict['std'].append(float(np.std(vals)) if vals else None)
                
    # 2. Run Wilcoxon signed-rank tests against DL methods
    if os.path.exists(detailed_path):
        with open(detailed_path, 'r') as f:
            dl_data = json.load(f)
            
        dl_noise = dl_data['noise_levels']
        methods = [m for m in dl_data['methods'].keys() if m != 'nlls']
        
        if 'wilcoxon_tests' not in nlls_data:
            nlls_data['wilcoxon_tests'] = {}
            
        for method in methods:
            test_key = f'{method}_vs_nlls'
            nlls_data['wilcoxon_tests'][test_key] = {}
            
            for metric in nlls_data['nlls'].keys():
                nlls_data['wilcoxon_tests'][test_key][metric] = {
                    'noise_levels': noise_levels,
                    'p_values': [],
                    'significant_005': [],
                    'significant_001': [],
                    'significant_0001': []
                }
                
                for nl in noise_levels:
                    nlls_vals = nlls_data['nlls'][metric]['per_patient'][str(nl)]
                    if None in nlls_vals or len(nlls_vals) < 200:
                        nlls_data['wilcoxon_tests'][test_key][metric]['p_values'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_005'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_001'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_0001'].append(None)
                        continue
                        
                    # Match noise level index in dl_data
                    dl_idx = dl_noise.index(nl)
                    dl_vals = dl_data['methods'][method][metric]['per_patient'][dl_idx]
                    
                    try:
                        stat, p = wilcoxon(dl_vals, nlls_vals)
                        p_val = float(p)
                        nlls_data['wilcoxon_tests'][test_key][metric]['p_values'].append(p_val)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_005'].append(bool(p_val < 0.05))
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_001'].append(bool(p_val < 0.01))
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_0001'].append(bool(p_val < 0.001))
                    except Exception as e:
                        print(f'Wilcoxon error for {method} - {metric} at sigma={nl}: {e}')
                        nlls_data['wilcoxon_tests'][test_key][metric]['p_values'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_005'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_001'].append(None)
                        nlls_data['wilcoxon_tests'][test_key][metric]['significant_0001'].append(None)
                        
        # Merge NLLS into dl_data for unified table generation
        dl_data['methods']['nlls'] = {}
        for metric, m_dict in nlls_data['nlls'].items():
            # Interpolate to 12 noise levels
            full_means = [None] * len(dl_noise)
            full_stds = [None] * len(dl_noise)
            for idx, nl in enumerate(noise_levels):
                dl_idx = dl_noise.index(nl)
                if idx < len(m_dict['mean']):
                    full_means[dl_idx] = m_dict['mean'][idx]
                    full_stds[dl_idx] = m_dict['std'][idx]
            dl_data['methods']['nlls'][metric] = {
                'mean': full_means,
                'std': full_stds,
                'per_patient': []
            }
            
        with open(detailed_path, 'w') as f:
            json.dump(dl_data, f, indent=2)
            print(f'Updated {detailed_path}')
            
    with open(nlls_path, 'w') as f:
        json.dump(nlls_data, f, indent=2)
        print(f'Updated {nlls_path}')
        
    print('NLLS statistical processing complete!')

if __name__ == '__main__':
    main()