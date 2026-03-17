#include "../include/tracer.h"

Tracer::Tracer() : step_counter(0) {
    trace = json::object();
    trace["success"] = true;
    trace["trace"] = json::array();
}

void Tracer::add_step(json step_data) {
    step_data["step"] = step_counter++;
    trace["trace"].push_back(step_data);
}

void Tracer::set_metadata(json metadata) {
    trace["metadata"] = metadata;
}

json Tracer::get_trace() {
    trace["total_steps"] = step_counter;
    return trace;
}