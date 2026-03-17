#ifndef TRACER_H
#define TRACER_H

#include <vector>
#include <string>
#include "nlohmann/json.hpp"

using json = nlohmann::json;
using namespace std;

class Tracer {
public:
    json trace;
    int step_counter;
    
    Tracer();
    void add_step(json step_data);
    void set_metadata(json metadata);
    json get_trace();
};

#endif