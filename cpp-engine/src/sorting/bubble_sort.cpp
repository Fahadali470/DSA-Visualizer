#include "../../include/sorting.h"
#include <algorithm>

json BubbleSort::execute(vector<int> arr) {
    Tracer tracer;
    int n = arr.size();
    int comparisons = 0;
    int swaps = 0;
    
    // Initial state
    json initial_step;
    initial_step["type"] = "initial";
    initial_step["description"] = "Initial array state";
    initial_step["array"] = arr;
    initial_step["comparing"] = nullptr;
    initial_step["swapped"] = false;
    initial_step["pass"] = 0;
    initial_step["iteration"] = 0;
    initial_step["sorted_until"] = -1;
    initial_step["highlight"] = json::array();
    tracer.add_step(initial_step);
    
    // Bubble sort algorithm with step tracing
    for (int i = 0; i < n - 1; i++) {
        bool swapped = false;
        
        for (int j = 0; j < n - i - 1; j++) {
            // Compare step
            json compare_step;
            compare_step["type"] = "compare";
            compare_step["description"] = "Pass " + to_string(i + 1) + ": Comparing arr[" + 
                                         to_string(j) + "]=" + to_string(arr[j]) + 
                                         " and arr[" + to_string(j + 1) + "]=" + to_string(arr[j + 1]);
            compare_step["array"] = arr;
            compare_step["comparing"] = json::array({j, j + 1});
            compare_step["swapped"] = false;
            compare_step["pass"] = i + 1;
            compare_step["iteration"] = j + 1;
            compare_step["sorted_until"] = n - i;
            compare_step["highlight"] = json::array({j, j + 1});
            tracer.add_step(compare_step);
            
            comparisons++;
            
            if (arr[j] > arr[j + 1]) {
                // Swap step
                json swap_step;
                swap_step["type"] = "swap";
                swap_step["description"] = "Swapping " + to_string(arr[j]) + " and " + 
                                          to_string(arr[j + 1]) + " because " + 
                                          to_string(arr[j]) + " > " + to_string(arr[j + 1]);
                
                swap(arr[j], arr[j + 1]);
                swaps++;
                swapped = true;
                
                swap_step["array"] = arr;
                swap_step["comparing"] = json::array({j, j + 1});
                swap_step["swapped"] = true;
                swap_step["pass"] = i + 1;
                swap_step["iteration"] = j + 1;
                swap_step["sorted_until"] = (j == n - i - 2) ? n - i - 1 : n - i;
                swap_step["highlight"] = json::array({j, j + 1});
                tracer.add_step(swap_step);
            } else {
                // No swap step
                json no_swap_step;
                no_swap_step["type"] = "no_swap";
                no_swap_step["description"] = "No swap needed: " + to_string(arr[j]) + 
                                              " <= " + to_string(arr[j + 1]);
                no_swap_step["array"] = arr;
                no_swap_step["comparing"] = json::array({j, j + 1});
                no_swap_step["swapped"] = false;
                no_swap_step["pass"] = i + 1;
                no_swap_step["iteration"] = j + 1;
                no_swap_step["sorted_until"] = n - i;
                no_swap_step["highlight"] = json::array({j, j + 1});
                tracer.add_step(no_swap_step);
            }
        }
        
        // Early termination if no swaps
        if (!swapped) {
            break;
        }
    }
    
    // Final state
    json final_step;
    final_step["type"] = "final";
    final_step["description"] = "Array is now sorted";
    final_step["array"] = arr;
    final_step["comparing"] = nullptr;
    final_step["swapped"] = false;
    final_step["pass"] = n - 1;
    final_step["iteration"] = 0;
    final_step["sorted_until"] = 0;
    
    json highlight = json::array();
    for (int i = 0; i < n; i++) {
        highlight.push_back(i);
    }
    final_step["highlight"] = highlight;
    tracer.add_step(final_step);
    
    // Set metadata
    json metadata;
    metadata["comparisons"] = comparisons;
    metadata["swaps"] = swaps;
    metadata["passes"] = n - 1;
    metadata["time_complexity"] = "O(n²)";
    metadata["space_complexity"] = "O(1)";
    tracer.set_metadata(metadata);
    
    json result = tracer.get_trace();
    result["algorithm"] = "bubble_sort";
    
    return result;
}