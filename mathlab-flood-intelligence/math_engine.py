"""Mathematical flood risk and Dijkstra route engine for an educational demo."""
import heapq, math
import numpy as np
GRID_SIZE = 25
RAINFALL_CAP_MM, RIVER_FLOW_CAP, DAM_RELEASE_CAP = 200.0, 2000.0, 1000.0
DRAINAGE_COEFFICIENT, CELL_SIZE_KM = 0.18, 0.5

def _number(data, key, default, low, high):
    value = data.get(key, default)
    if isinstance(value, bool): raise ValueError(f'{key} must be a number.')
    try: value = float(value)
    except (TypeError, ValueError): raise ValueError(f'{key} must be a valid number.')
    if not math.isfinite(value) or not low <= value <= high:
        raise ValueError(f'{key} must be between {low:g} and {high:g}.')
    return value

def validate_inputs(data):
    return {'rainfall': _number(data,'rainfall',40,0,500), 'river_flow': _number(data,'river_flow',500,0,5000),
            'dam_release': _number(data,'dam_release',100,0,3000), 'duration': _number(data,'duration',6,1,72)}

def terrain_susceptibility(row, col):
    x, y = col/(GRID_SIZE-1), row/(GRID_SIZE-1)
    valley = math.exp(-((y-(0.48+0.12*math.sin(2.8*x)))**2)/0.035)
    basin = math.exp(-(((x-0.72)**2)/0.10+((y-0.72)**2)/0.12))
    variation = 0.08*(math.sin(8*x)*math.cos(7*y)+1)
    return max(0.0,min(1.0,0.12+0.58*valley+0.22*basin+variation))

def _category(v): return 'Low' if v < 25 else 'Moderate' if v < 50 else 'High' if v < 75 else 'Severe'

def simulate_flood(rainfall, river_flow, dam_release, duration):
    p, q, d = min(rainfall/RAINFALL_CAP_MM,1), min(river_flow/RIVER_FLOW_CAP,1), min(dam_release/DAM_RELEASE_CAP,1)
    inflow = 0.40*p + 0.30*q + 0.20*d
    k = DRAINAGE_COEFFICIENT
    # Exact solution for constant inflow and H(0)=0: H(t)=I/k(1-exp(-kt)).
    h = (inflow/k)*(1-math.exp(-k*duration))
    accumulation = min(h/(1/k),1)
    grid_array = np.zeros((GRID_SIZE, GRID_SIZE), dtype=float)
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            terrain=terrain_susceptibility(r,c)
            weighted=0.40*p+0.30*q+0.20*d+0.10*terrain
            grid_array[r,c]=max(0,min(100,100*(weighted+0.10*accumulation*terrain)))
    grid = np.round(grid_array, 2).tolist()
    avg=float(np.mean(grid_array))
    return {'grid_size':GRID_SIZE,'risk_grid':grid,'average_risk':round(avg,2),
            'peak_risk':round(max(map(max,grid)),2),'risk_category':_category(avg),
            'normalized':{'rainfall':round(p,3),'river_flow':round(q,3),'dam_release':round(d,3)},
            'water_accumulation_index':round(h,3),'inflow_index':round(inflow,3),'duration_hours':duration,
            'assumptions':{'rainfall_cap_mm':RAINFALL_CAP_MM,'river_flow_cap_m3s':RIVER_FLOW_CAP,
            'dam_release_cap_m3s':DAM_RELEASE_CAP,'drainage_coefficient_per_hour':k,'cell_size_km':CELL_SIZE_KM}}

def _cell(v,name):
    if isinstance(v,bool): raise ValueError(f'{name} is invalid.')
    try: v=int(v)
    except (TypeError,ValueError): raise ValueError(f'{name} is invalid.')
    if not 0 <= v < GRID_SIZE: raise ValueError(f'{name} must be between 0 and {GRID_SIZE-1}.')
    return v

def _dijkstra(risk,start,goal,penalty):
    rows,cols=len(risk),len(risk[0]); dist=[[float('inf')]*cols for _ in range(rows)]; prev={}
    dist[start[0]][start[1]]=0; queue=[(0,start)]; directions=((-1,0),(1,0),(0,-1),(0,1))
    while queue:
        cost,(r,c)=heapq.heappop(queue)
        if cost != dist[r][c]: continue
        if (r,c)==goal: break
        for dr,dc in directions:
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols:
                step=1+(risk[nr][nc]/25 if penalty else 0)
                new=cost+step
                if new<dist[nr][nc]: dist[nr][nc]=new; prev[(nr,nc)]=(r,c); heapq.heappush(queue,(new,(nr,nc)))
    if not math.isfinite(dist[goal[0]][goal[1]]): raise ValueError('No route found.')
    path=[goal]
    while path[-1]!=start: path.append(prev[path[-1]])
    path.reverse(); return path,dist[goal[0]][goal[1]]

def calculate_routes(risk_grid,start_row,start_col,end_row,end_col):
    if not isinstance(risk_grid,list) or len(risk_grid)!=GRID_SIZE: raise ValueError('Invalid risk grid.')
    start=(_cell(start_row,'Start row'),_cell(start_col,'Start column'))
    end=(_cell(end_row,'Destination row'),_cell(end_col,'Destination column'))
    if start==end: raise ValueError('Start and destination must be different map cells.')
    def pack(path,cost):
        return {'cells':[{'row':r,'col':c} for r,c in path],'grid_steps':len(path)-1,
                'approx_distance_km':round((len(path)-1)*CELL_SIZE_KM,2),'optimization_cost':round(cost,2),
                'mean_cell_risk':round(sum(risk_grid[r][c] for r,c in path)/len(path),2)}
    p1,c1=_dijkstra(risk_grid,start,end,False); p2,c2=_dijkstra(risk_grid,start,end,True)
    return {'distance_priority':pack(p1,c1),'risk_penalized':pack(p2,c2)}
