def validate_visualization_input(data):
    """
    Validate visualization input data
    Returns: (is_valid, error_message, validated_data)
    """
    algorithm = data.get('algorithm')
    input_data = data.get('input')
    
    if not algorithm:
        return False, {'algorithm': ['Algorithm is required']}, None
    
    if not input_data:
        return False, {'input': ['Input data is required']}, None
    
    # Validate based on algorithm type
    if algorithm in ['bubble_sort', 'merge_sort', 'quick_sort', 'heap_sort', 
                     'insertion_sort', 'selection_sort']:
        return validate_sorting_input(algorithm, input_data)
    
    elif algorithm in ['linked_list_insert', 'linked_list_delete', 'linked_list_reverse']:
        return validate_linked_list_input(algorithm, input_data)
    
    elif algorithm in ['bst_insert', 'bst_delete', 'bst_search']:
        return validate_bst_input(algorithm, input_data)
    
    elif algorithm in ['graph_bfs', 'graph_dfs']:
        return validate_graph_input(algorithm, input_data)
    
    else:
        return False, {'algorithm': ['Unsupported algorithm']}, None


def validate_sorting_input(algorithm, input_data):
    array = input_data.get('array')
    
    if not array:
        return False, {'array': ['Array is required']}, None
    
    if not isinstance(array, list):
        return False, {'array': ['Array must be a list']}, None
    
    if len(array) < 2:
        return False, {'array': ['Array must contain at least 2 elements']}, None
    
    if len(array) > 20:
        return False, {'array': ['Array cannot contain more than 20 elements']}, None
    
    if not all(isinstance(x, (int, float)) and isinstance(x, int) for x in array):
        return False, {'array': ['Array must contain only integers']}, None
    
    return True, None, {'algorithm': algorithm, 'input': {'array': array}}


def validate_linked_list_input(algorithm, input_data):
    initial_list = input_data.get('initial_list')
    
    if not initial_list:
        return False, {'initial_list': ['Initial list is required']}, None
    
    if not isinstance(initial_list, list):
        return False, {'initial_list': ['Initial list must be a list']}, None
    
    if len(initial_list) > 15:
        return False, {'initial_list': ['List cannot contain more than 15 elements']}, None
    
    if not all(isinstance(x, int) for x in initial_list):
        return False, {'initial_list': ['List must contain only integers']}, None
    
    if algorithm == 'linked_list_insert':
        value = input_data.get('value')
        position = input_data.get('position')
        
        if value is None:
            return False, {'value': ['Value is required']}, None
        
        if position is None:
            return False, {'position': ['Position is required']}, None
        
        if not isinstance(position, int) or position < 0 or position > len(initial_list):
            return False, {'position': ['Invalid position']}, None
    
    return True, None, {'algorithm': algorithm, 'input': input_data}


def validate_bst_input(algorithm, input_data):
    keys = input_data.get('keys')
    
    if not keys:
        return False, {'keys': ['Keys are required']}, None
    
    if not isinstance(keys, list):
        return False, {'keys': ['Keys must be a list']}, None
    
    if len(keys) > 15:
        return False, {'keys': ['Cannot insert more than 15 keys']}, None
    
    if not all(isinstance(x, int) for x in keys):
        return False, {'keys': ['Keys must be integers']}, None
    
    return True, None, {'algorithm': algorithm, 'input': input_data}


def validate_graph_input(algorithm, input_data):
    vertices = input_data.get('vertices')
    edges = input_data.get('edges')
    start_vertex = input_data.get('start_vertex')
    
    if vertices is None:
        return False, {'vertices': ['Number of vertices is required']}, None
    
    if not isinstance(vertices, int) or vertices < 2 or vertices > 15:
        return False, {'vertices': ['Vertices must be between 2 and 15']}, None
    
    if not edges:
        return False, {'edges': ['Edges are required']}, None
    
    if not isinstance(edges, list):
        return False, {'edges': ['Edges must be a list']}, None
    
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2:
            return False, {'edges': ['Each edge must be [u, v]']}, None
        if not all(isinstance(x, int) for x in edge):
            return False, {'edges': ['Edge vertices must be integers']}, None
        if edge[0] >= vertices or edge[1] >= vertices:
            return False, {'edges': ['Edge vertex out of range']}, None
    
    if start_vertex is None:
        return False, {'start_vertex': ['Start vertex is required']}, None
    
    if not isinstance(start_vertex, int) or start_vertex < 0 or start_vertex >= vertices:
        return False, {'start_vertex': ['Invalid start vertex']}, None
    
    return True, None, {'algorithm': algorithm, 'input': input_data}