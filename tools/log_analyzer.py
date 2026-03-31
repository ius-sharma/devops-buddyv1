def analyze_log(log_text: str) -> str:
    issues = []
    
    keywords = {
        "error": "❌ Error found",
        "failed": "❌ Failure detected", 
        "exception": "⚠️ Exception occurred",
        "permission denied": "🔒 Permission issue",
        "not found": "🔍 Missing file/resource",
        "timeout": "⏱️ Timeout issue",
        "connection refused": "🌐 Connection problem",
        "out of memory": "💾 Memory issue",
    }
    
    # Comma aur newline dono se split karo
    lines = log_text.replace(",", "\n").split('\n')
    
    seen = set()  # Duplicate lines skip karo
    for line in lines:
        line = line.strip()
        if not line:
            continue
        for keyword, message in keywords.items():
            if keyword in line.lower() and line not in seen:
                issues.append(f"{message}: {line}")
                seen.add(line)
    
    if not issues:
        return "✅ No obvious issues found in log."
    
    return "\n".join(issues)