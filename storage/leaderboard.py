import json 


def load_results(path):
    try:
        with open (path,'r') as file:
            results=json.load(file)
            return results
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    
def save_result(path, result):
    
    results = load_results(path)
    results.append(result)
    with open(path, 'w') as file:
        json.dump(results,file)
        
def rank(r):
    return (-r['score'],r['time'],r['attempts'])        
        
def top_result(path, level):
    results = load_results(path)
    filtered = []
    for r in results:
        if r['level'] == level:
            filtered.append(r)

    return sorted(filtered, key=rank)
        
x=top_result('E:/ITI/02. Python Programming/Project/results.json','easy')
print(x)  
        
        
