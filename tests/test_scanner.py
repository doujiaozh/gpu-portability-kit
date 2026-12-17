from gpu_portability_kit.scanner import scan_text


def test_detects_direct_cuda_call():
    findings = scan_text("x = tensor.cuda()\n")
    assert any(f.rule_id == "CUDA-001" for f in findings)


def test_detects_torch_cuda():
    findings = scan_text("torch.cuda.is_available()\n")
    assert any(f.rule_id == "CUDA-002" for f in findings)


def test_detects_hardcoded_device_string():
    findings = scan_text("device = 'cuda:0'\n")
    assert any(f.rule_id == "CUDA-003" for f in findings)


def test_detects_to_cuda_call():
    findings = scan_text('x = tensor.to("cuda")\n')
    assert any(f.rule_id == "CUDA-007" for f in findings)


def test_detects_torch_device_cuda():
    findings = scan_text('dev = torch.device("cuda:0")\n')
    assert any(f.rule_id == "CUDA-008" for f in findings)


def test_cpu_code_has_no_findings():
    findings = scan_text("x = tensor.to('cpu')\n")
    assert findings == []
