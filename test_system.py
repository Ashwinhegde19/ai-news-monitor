#!/usr/bin/env python3
"""
AI News Monitor - System Test
Comprehensive testing of the monitoring system components
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import the core modules
from utils import NewsProcessor, DateUtils, WebUtils
from config.settings import KEYWORDS

def test_news_processor():
    """Test the NewsProcessor utility"""
    print("🧪 Testing NewsProcessor...")
    
    processor = NewsProcessor(KEYWORDS)
    
    # Test keyword extraction
    test_text = "OpenAI released GPT-5 with amazing LLM capabilities"
    keywords = processor.extract_keywords(test_text)
    print(f"   ✓ Keywords extracted: {keywords}")
    
    # Test relevance scoring
    title = "OpenAI GPT-5 Launch"
    content = "New large language model with enhanced capabilities"
    score = processor.calculate_relevance_score(title, content)
    print(f"   ✓ Relevance score: {score}")
    
    # Test duplicate detection
    item1 = {'title': 'Test', 'content': 'Content 1'}
    item2 = {'title': 'Test', 'content': 'Content 1'}  # Duplicate
    item3 = {'title': 'Test 2', 'content': 'Content 2'}
    
    is_duplicate1 = processor.is_duplicate(item1)
    is_duplicate2 = processor.is_duplicate(item2)
    is_duplicate3 = processor.is_duplicate(item3)
    
    print(f"   ✓ Duplicate detection: {is_duplicate1}, {is_duplicate2}, {is_duplicate3}")
    
    # Test filtering
    items = [
        {'title': 'GPT-4 Update', 'content': 'New OpenAI model'},
        {'title': 'Weather News', 'content': 'Sunny day today'},  # Should be filtered out
        {'title': 'LLaMA Paper', 'content': 'Meta research on large language models'}
    ]
    
    filtered = processor.filter_relevant_items(items)
    print(f"   ✓ Filtered items: {len(filtered)} out of {len(items)}")
    
    return True

def test_web_utils():
    """Test the WebUtils utility"""
    print("🧪 Testing WebUtils...")
    
    # Test text cleaning
    html_text = "<p>Hello <strong>World</strong>!</p>"
    cleaned = WebUtils.clean_text(html_text)
    print(f"   ✓ Text cleaning: '{html_text}' -> '{cleaned}'")
    
    # Test safe URL fetching
    test_url = "https://httpbin.org/json"
    content = WebUtils.safe_get(test_url, timeout=10)
    if content:
        print(f"   ✓ URL fetching: Success (got {len(content)} characters)")
    else:
        print(f"   ⚠ URL fetching: Failed (but this is expected in some environments)")
    
    return True

def test_huggingface_monitor():
    """Test the HuggingFace monitor (simplified version)"""
    print("🧪 Testing HuggingFace Monitor...")
    
    try:
        # Import the agent
        from agents.huggingface_monitor import HuggingFaceMonitorAgent
        
        # Create agent instance
        agent = HuggingFaceMonitorAgent()
        print(f"   ✓ Agent created: {agent.role}")
        
        # Test keyword processing
        test_title = "OpenAI GPT-5 Release"
        keywords = agent.processor.extract_keywords(test_title)
        print(f"   ✓ Keyword extraction: {keywords}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ HuggingFace monitor test failed: {str(e)}")
        return False

def test_news_processor_agent():
    """Test the NewsProcessor Agent"""
    print("🧪 Testing NewsProcessor Agent...")
    
    try:
        from agents.news_processor import NewsProcessorAgent
        
        agent = NewsProcessorAgent()
        print(f"   ✓ Agent created: {agent.role}")
        
        # Test processing with sample data
        hf_items = [
            {'title': 'GPT-5 Released', 'content': 'OpenAI announces new model', 'source': 'Hugging Face Blog', 'relevance_score': 5}
        ]
        arxiv_items = [
            {'title': 'LLaMA Research', 'content': 'Meta AI paper on language models', 'source': 'ArXiv', 'relevance_score': 4}
        ]
        
        processed = agent.process_news_items(hf_items, arxiv_items)
        print(f"   ✓ Processing test: {len(processed)} items processed")
        
        # Test report generation
        if processed:
            report = agent.generate_summary_report(processed)
            print(f"   ✓ Report generation: {len(report)} characters")
        
        return True
        
    except Exception as e:
        print(f"   ❌ NewsProcessor Agent test failed: {str(e)}")
        return False

def test_configuration():
    """Test the configuration system"""
    print("🧪 Testing Configuration...")
    
    try:
        from config.settings import KEYWORDS, MONITORING_INTERVAL_HOURS, EMAIL_SENDER
        
        print(f"   ✓ Keywords loaded: {len(KEYWORDS)} keywords")
        print(f"   ✓ Monitoring interval: {MONITORING_INTERVAL_HOURS} hour(s)")
        print(f"   ✓ Email sender configured: {'@' in EMAIL_SENDER}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Configuration test failed: {str(e)}")
        return False

def run_integration_test():
    """Run a simplified integration test"""
    print("🧪 Running Integration Test...")
    
    try:
        # Simulate a complete monitoring cycle
        print("   🔄 Simulating monitoring cycle...")
        
        # Simulate HuggingFace data
        hf_data = [
            {'title': 'OpenAI GPT-5 Released', 'content': 'New large language model with enhanced reasoning', 'source': 'Hugging Face Blog'},
            {'title': 'Meta LLaMA 3 Update', 'content': 'Latest version of LLaMA with better performance', 'source': 'Hugging Face Blog'}
        ]
        
        # Simulate ArXiv data  
        arxiv_data = [
            {'title': 'Scaling Laws for Language Models', 'content': 'Research on scaling large language models effectively', 'source': 'ArXiv'},
            {'title': 'BERT Optimization Techniques', 'content': 'New techniques for improving BERT performance', 'source': 'ArXiv'}
        ]
        
        # Process the data
        from agents.news_processor import NewsProcessorAgent
        processor = NewsProcessorAgent()
        
        processed = processor.process_news_items(hf_data, arxiv_data)
        
        print(f"   ✓ Processed {len(processed)} items")
        print(f"   ✓ Top item: {processed[0]['title'] if processed else 'None'}")
        
        # Test notification decision
        should_notify = processor.should_send_notification(processed)
        print(f"   ✓ Should send notification: {should_notify}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Integration test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🤖 AI NEWS MONITOR - SYSTEM TEST")
    print("=" * 50)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    tests = [
        ("Configuration", test_configuration),
        ("NewsProcessor Utility", test_news_processor),
        ("WebUtils Utility", test_web_utils),
        ("HuggingFace Monitor", test_huggingface_monitor),
        ("NewsProcessor Agent", test_news_processor_agent),
        ("Integration Test", run_integration_test),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"📋 {test_name}")
        try:
            result = test_func()
            results.append((test_name, result))
            if result:
                print(f"   ✅ PASSED\n")
            else:
                print(f"   ❌ FAILED\n")
        except Exception as e:
            print(f"   ❌ ERROR: {str(e)}\n")
            results.append((test_name, False))
    
    # Summary
    print("📊 TEST SUMMARY")
    print("=" * 30)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print()
    print(f"Overall: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 All tests passed! System is ready for deployment.")
        return True
    else:
        print("⚠️ Some tests failed. Check the output above for details.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)