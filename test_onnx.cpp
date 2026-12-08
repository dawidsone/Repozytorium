#include <onnxruntime_cxx_api.h>
#include <iostream>
#include <vector>

int main() {
    Ort::Env env(ORT_LOGGING_LEVEL_WARNING, "test");
    for (const auto& p : Ort::GetAvailableProviders()) {
        std::cout << "Provider: " << p << "\n";
    }
    Ort::MemoryInfo mem = Ort::MemoryInfo::CreateCpu(OrtArenaAllocator, OrtMemTypeDefault);
    std::vector<float> data = {1.0f, 2.0f, 3.0f, 4.0f};
    std::vector<int64_t> shape = {2, 2};
    Ort::Value tensor = Ort::Value::CreateTensor<float>(mem, data.data(), data.size(), shape.data(), shape.size());
    std::cout << "Tensor OK: " << (tensor.IsTensor() ? "TAK" : "NIE") << "\n";
    return 0;
}