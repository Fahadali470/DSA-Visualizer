#include <iostream>
#include <string>
#include "../include/nlohmann/json.hpp"
#include "../include/sorting.h"

using json = nlohmann::json;
using namespace std;

int main() {
    try {
        // Read JSON input from stdin
        json input;
        cin >> input;
        
        string algorithm = input["algorithm"];
        json input_data = input["input"];
        
        json result;
        
        // Route to appropriate algorithm
        if (algorithm == "bubble_sort") {
            vector<int> arr = input_data["array"].get<vector<int>>();
            result = BubbleSort::execute(arr);
            result["input"] = input_data;
        }
        // Add other algorithms here later
        else {
            result["success"] = false;
            result["error"] = "Unsupported algorithm: " + algorithm;
            result["algorithm"] = algorithm;
        }
        
        // Output result as JSON
        cout << result.dump(2) << endl;
        
        return 0;
    }
    catch (const exception& e) {
        json error_result;
        error_result["success"] = false;
        error_result["error"] = string("Exception: ") + e.what();
        cout << error_result.dump(2) << endl;
        return 1;
    }
}