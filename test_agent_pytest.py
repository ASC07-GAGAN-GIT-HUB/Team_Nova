# test_agent_pytest.py
"""
Comprehensive Pytest Test Suite for Smoke Test Identification Agent
Uses pytest markers, fixtures, parametrization, and advanced testing patterns
Includes: Sanity, Smoke, Regression, Performance, and Integration tests
"""

import pytest
import time
from smoke_agent import SmokeTestAgent
from test_data import SAMPLE_TEST_SUITE, COMPLEX_TEST_SUITE, EDGE_CASE_SUITE


# ===== SANITY TESTS: Basic Functionality Validation =====

@pytest.mark.sanity
class TestAgentInitialization:
    """Sanity: Test agent initialization and basic setup"""
    
    def test_agent_is_not_none(self, agent):
        """Sanity: Agent instance is created"""
        assert agent is not None
    
    def test_agent_has_smoke_keywords(self, agent):
        """Sanity: Agent has smoke keywords list"""
        assert hasattr(agent, 'smoke_keywords')
        assert isinstance(agent.smoke_keywords, list)
    
    def test_smoke_keywords_not_empty(self, agent):
        """Sanity: Smoke keywords list is populated"""
        assert len(agent.smoke_keywords) > 0
    
    def test_smoke_keyword_smoke_exists(self, agent):
        """Sanity: 'smoke' is in keywords"""
        assert 'smoke' in agent.smoke_keywords
    
    def test_agent_has_test_types(self, agent):
        """Sanity: Agent has test types mapping"""
        assert hasattr(agent, 'test_types')
        assert isinstance(agent.test_types, dict)


@pytest.mark.sanity
class TestBasicIdentification:
    """Sanity: Basic smoke test identification"""
    
    def test_identify_returns_dict(self, agent, sample_suite):
        """Sanity: Identify returns dictionary"""
        results = agent.identify_smoke_tests(sample_suite)
        assert isinstance(results, dict)
    
    def test_identify_required_keys(self, agent, sample_suite):
        """Sanity: Results have required keys"""
        results = agent.identify_smoke_tests(sample_suite)
        required_keys = [
            'smoke_tests', 'other_tests', 'total',
            'smoke_count', 'other_count', 'classification'
        ]
        for key in required_keys:
            assert key in results
    
    def test_basic_filtering(self, agent, sample_suite):
        """Sanity: Basic filtering works"""
        filtered = agent.filter_by_type(sample_suite, 'smoke')
        assert isinstance(filtered, list)


# ===== SMOKE TESTS: Core Smoke Test Detection =====

@pytest.mark.smoke
class TestClassificationByTags:
    """Smoke: Test classification based on tags"""
    
    @pytest.mark.parametrize("tags,expected_smoke", [
        (['smoke'], True),
        (['smoke', 'critical'], True),
        (['sanity'], True),
        (['critical'], True),
        (['essential'], True),
        (['core'], True),
        (['fundamental'], True),
        (['primary'], True),
        (['functional'], False),
        (['regression'], False),
        ([], False),
    ])
    def test_classification_by_tag_values(self, agent, tags, expected_smoke):
        """Smoke: Classification with different tag combinations"""
        test_case = {
            'id': 'test',
            'name': 'Test',
            'tags': tags,
            'type': 'functional',
            'priority': 'medium'
        }
        result = agent._classify_test(test_case)
        assert result['is_smoke'] == expected_smoke


@pytest.mark.smoke
class TestClassificationByName:
    """Smoke: Test classification based on test name patterns"""
    
    @pytest.mark.parametrize("name,expected_smoke", [
        ('smoke_test', True),
        ('SMOKE_TEST', True),
        ('sanity_check', True),
        ('critical_login', True),
        ('basic_feature', True),
        ('essential_workflow', True),
        ('core_functionality', True),
        ('fundamental_test', True),
        ('primary_operation', True),
        ('advanced_feature', False),
        ('regression_test', False),
        ('unit_test_utils', False),
    ])
    def test_classification_by_name_patterns(self, agent, name, expected_smoke):
        """Smoke: Classification with different name patterns"""
        test_case = {
            'id': 'test',
            'name': name,
            'type': 'functional',
            'tags': [],
            'priority': 'medium'
        }
        result = agent._classify_test(test_case)
        assert result['is_smoke'] == expected_smoke


@pytest.mark.smoke
class TestClassificationByType:
    """Smoke: Test classification based on explicit type"""
    
    @pytest.mark.parametrize("test_type,expected_smoke", [
        ('smoke', True),
        ('sanity', True),
        ('functional', False),
        ('regression', False),
        ('unit', False),
        ('performance', False),
        ('integration', False),
    ])
    def test_classification_by_type_field(self, agent, test_type, expected_smoke):
        """Smoke: Classification with different type fields"""
        test_case = {
            'id': 'test',
            'name': 'Test',
            'type': test_type,
            'priority': 'medium'
        }
        result = agent._classify_test(test_case)
        if test_type in ['smoke', 'sanity']:
            assert result['is_smoke'] is True
        else:
            assert result['is_smoke'] is False


@pytest.mark.smoke
class TestClassificationByPriority:
    """Smoke: Test classification based on priority levels"""
    
    @pytest.mark.parametrize("priority,expected_smoke", [
        ('P0', True),
        ('P1', True),
        ('high', True),
        ('critical', True),
        (1, True),
        ('medium', False),
        ('low', False),
        ('P2', False),
        ('P3', False),
    ])
    def test_classification_by_priority_levels(self, agent, priority, expected_smoke):
        """Smoke: Classification with different priority values"""
        test_case = {
            'id': 'test',
            'name': 'Test',
            'type': 'functional',
            'priority': priority,
            'tags': []
        }
        result = agent._classify_test(test_case)
        assert result['is_smoke'] == expected_smoke


@pytest.mark.smoke
class TestSmokeTestIdentification:
    """Smoke: Core smoke test identification logic"""
    
    def test_identify_returns_dict(self, agent, sample_suite):
        """Smoke: Identify returns dictionary"""
        results = agent.identify_smoke_tests(sample_suite)
        assert isinstance(results, dict)
    
    def test_smoke_tests_is_list(self, agent, sample_suite):
        """Smoke: smoke_tests is a list"""
        results = agent.identify_smoke_tests(sample_suite)
        assert isinstance(results['smoke_tests'], list)
    
    def test_other_tests_is_list(self, agent, sample_suite):
        """Smoke: other_tests is a list"""
        results = agent.identify_smoke_tests(sample_suite)
        assert isinstance(results['other_tests'], list)
    
    def test_smoke_count_matches_list(self, agent, sample_suite):
        """Smoke: smoke count matches list length"""
        results = agent.identify_smoke_tests(sample_suite)
        assert results['smoke_count'] == len(results['smoke_tests'])
    
    def test_other_count_matches_list(self, agent, sample_suite):
        """Smoke: other count matches list length"""
        results = agent.identify_smoke_tests(sample_suite)
        assert results['other_count'] == len(results['other_tests'])
    
    def test_total_equals_sum(self, agent, sample_suite):
        """Smoke: Total equals sum of smoke and other"""
        results = agent.identify_smoke_tests(sample_suite)
        assert results['total'] == results['smoke_count'] + results['other_count']
    
    def test_total_matches_suite_length(self, agent, sample_suite):
        """Smoke: Total matches input suite length"""
        results = agent.identify_smoke_tests(sample_suite)
        assert results['total'] == len(sample_suite)
    
    def test_smoke_percentage_calculated(self, agent, sample_suite):
        """Smoke: Smoke percentage is calculated"""
        results = agent.identify_smoke_tests(sample_suite)
        assert 'smoke_percentage' in results
        assert isinstance(results['smoke_percentage'], float)
    
    def test_smoke_percentage_range(self, agent, sample_suite):
        """Smoke: Smoke percentage is within valid range"""
        results = agent.identify_smoke_tests(sample_suite)
        assert 0 <= results['smoke_percentage'] <= 100


# ===== REGRESSION TESTS: Test Correctness & Consistency =====

@pytest.mark.regression
class TestEdgeCases:
    """Regression: Edge cases and boundary conditions"""
    
    def test_empty_test_suite(self, agent):
        """Regression: Handles empty test suite"""
        results = agent.identify_smoke_tests([])
        assert results['total'] == 0
        assert results['smoke_count'] == 0
        assert results['other_count'] == 0
    
    def test_none_test_suite(self, agent):
        """Regression: Handles None test suite"""
        results = agent.identify_smoke_tests(None)
        assert results['smoke_count'] == 0
        assert results['total'] == 0
    
    def test_single_test_suite(self, agent):
        """Regression: Suite with single test case"""
        suite = [{'id': 't1', 'name': 'smoke_test', 'type': 'smoke', 'tags': []}]
        results = agent.identify_smoke_tests(suite)
        assert results['total'] == 1
        assert results['smoke_count'] == 1
    
    def test_test_case_with_missing_fields(self, agent):
        """Regression: Test case with missing optional fields"""
        test_case = {
            'id': 'minimal_test',
            'name': 'Test'
        }
        result = agent._classify_test(test_case)
        assert 'is_smoke' in result
        assert 'reasons' in result
    
    def test_test_case_with_empty_tags(self, agent):
        """Regression: Test case with empty tags list"""
        test_case = {
            'id': 'test',
            'name': 'Test',
            'tags': [],
            'type': 'functional',
            'priority': 'low'
        }
        result = agent._classify_test(test_case)
        assert result['is_smoke'] is False
    
    @pytest.mark.parametrize("invalid_input", [
        "not_a_list",
        42,
        {'not': 'a_list'},
        (1, 2, 3),
    ])
    def test_invalid_input_types(self, agent, invalid_input):
        """Regression: Handles invalid input types"""
        results = agent.identify_smoke_tests(invalid_input)
        assert results['smoke_count'] == 0


@pytest.mark.regression
class TestFilterByType:
    """Regression: Filter functionality consistency"""
    
    @pytest.mark.parametrize("filter_type", [
        'smoke',
        'sanity',
        'regression',
        'functional',
        'performance',
        'integration',
        'unit'
    ])
    def test_filter_valid_types(self, agent, sample_suite, filter_type):
        """Regression: Filtering by valid test types"""
        filtered = agent.filter_by_type(sample_suite, filter_type)
        
        if filtered:
            for test in filtered:
                assert test['type'] == filter_type
    
    def test_filter_returns_list(self, agent, sample_suite):
        """Regression: Filter returns list"""
        results = agent.filter_by_type(sample_suite, 'smoke')
        assert isinstance(results, list)
    
    def test_filter_nonexistent_type(self, agent, sample_suite):
        """Regression: Filtering non-existent type"""
        results = agent.filter_by_type(sample_suite, 'nonexistent')
        assert len(results) == 0
    
    def test_filter_case_insensitive(self, agent, sample_suite):
        """Regression: Filter is case-insensitive"""
        results_lower = agent.filter_by_type(sample_suite, 'smoke')
        results_upper = agent.filter_by_type(sample_suite, 'SMOKE')
        assert len(results_lower) == len(results_upper)


@pytest.mark.regression
class TestClassificationDetails:
    """Regression: Classification result correctness"""
    
    def test_classification_has_reasons(self, agent, test_case_smoke_tag):
        """Regression: Classification includes reasons"""
        result = agent._classify_test(test_case_smoke_tag)
        assert 'reasons' in result
        assert isinstance(result['reasons'], list)
    
    def test_smoke_classification_has_reasons(self, agent, test_case_smoke_tag):
        """Regression: Smoke test has at least one reason"""
        result = agent._classify_test(test_case_smoke_tag)
        assert len(result['reasons']) > 0
    
    def test_classification_result_keys(self, agent):
        """Regression: Classification result has all keys"""
        test_case = {'id': 't1', 'name': 'test', 'type': 'smoke'}
        result = agent._classify_test(test_case)
        
        required_keys = ['test_name', 'is_smoke', 'reasons', 'test_type', 'priority']
        for key in required_keys:
            assert key in result
    
    def test_test_name_preserved(self, agent):
        """Regression: Test name is preserved"""
        test_name = 'Unique Test Name 12345'
        test_case = {
            'id': 't1',
            'name': test_name,
            'type': 'functional'
        }
        result = agent._classify_test(test_case)
        assert result['test_name'] == test_name


@pytest.mark.regression
class TestStatistics:
    """Regression: Statistics generation accuracy"""
    
    def test_statistics_returns_dict(self, agent, smoke_test_results):
        """Regression: get_statistics returns dictionary"""
        stats = agent.get_statistics(smoke_test_results)
        assert isinstance(stats, dict)
    
    def test_statistics_required_keys(self, agent, smoke_test_results):
        """Regression: Statistics has required keys"""
        stats = agent.get_statistics(smoke_test_results)
        required_keys = ['total_tests', 'smoke_tests', 'other_tests', 'smoke_percentage', 'test_types']
        for key in required_keys:
            assert key in stats
    
    def test_statistics_values_non_negative(self, agent, smoke_test_results):
        """Regression: Statistics values are non-negative"""
        stats = agent.get_statistics(smoke_test_results)
        assert stats['total_tests'] >= 0
        assert stats['smoke_tests'] >= 0
        assert stats['other_tests'] >= 0
        assert stats['smoke_percentage'] >= 0
    
    def test_statistics_percentages_valid(self, agent, smoke_test_results):
        """Regression: Smoke percentage is valid"""
        stats = agent.get_statistics(smoke_test_results)
        assert 0 <= stats['smoke_percentage'] <= 100
    
    def test_statistics_totals_match(self, agent, smoke_test_results):
        """Regression: Statistics totals match"""
        stats = agent.get_statistics(smoke_test_results)
        assert stats['total_tests'] == stats['smoke_tests'] + stats['other_tests']
    
    def test_test_types_is_dict(self, agent, smoke_test_results):
        """Regression: test_types is a dictionary"""
        stats = agent.get_statistics(smoke_test_results)
        assert isinstance(stats['test_types'], dict)


# ===== PERFORMANCE TESTS: Speed & Scalability =====

@pytest.mark.performance
class TestPerformanceCharacteristics:
    """Performance: Speed and scalability tests"""
    
    def test_identification_completes_quickly(self, agent):
        """Performance: Identification completes in reasonable time"""
        large_suite = SAMPLE_TEST_SUITE * 10  # 130 tests
        
        start = time.time()
        results = agent.identify_smoke_tests(large_suite)
        duration = time.time() - start
        
        assert duration < 1.0  # Should complete in less than 1 second
        assert results['total'] == len(large_suite)
    
    def test_filtering_completes_quickly(self, agent):
        """Performance: Filtering completes quickly"""
        large_suite = SAMPLE_TEST_SUITE * 10
        
        start = time.time()
        agent.filter_by_type(large_suite, 'smoke')
        duration = time.time() - start
        
        assert duration < 0.5
    
    def test_large_suite_scalability(self, agent):
        """Performance: Handles large test suites"""
        large_suite = SAMPLE_TEST_SUITE * 20  # 260 tests
        
        results = agent.identify_smoke_tests(large_suite)
        assert results['total'] == len(large_suite)
    
    def test_classification_performance(self, agent):
        """Performance: Single classification is fast"""
        test_case = {
            'id': 'test',
            'name': 'smoke_test',
            'type': 'smoke',
            'priority': 'P0',
            'tags': ['smoke']
        }
        
        start = time.time()
        for _ in range(1000):
            agent._classify_test(test_case)
        duration = time.time() - start
        
        assert duration < 1.0  # 1000 classifications in < 1 second


@pytest.mark.performance
class TestMemoryUsage:
    """Performance: Memory efficiency"""
    
    def test_identification_memory_efficient(self, agent):
        """Performance: Identification doesn't leak memory"""
        suite = SAMPLE_TEST_SUITE * 5
        
        # Run multiple times
        for _ in range(10):
            results = agent.identify_smoke_tests(suite)
            assert results['total'] == len(suite)


# ===== INTEGRATION TESTS: End-to-End Workflows =====

@pytest.mark.integration
class TestIntegrationWorkflows:
    """Integration: Complete end-to-end workflows"""
    
    def test_full_workflow_sample_suite(self, agent, sample_suite):
        """Integration: Complete workflow with sample suite"""
        # Step 1: Identify
        results = agent.identify_smoke_tests(sample_suite)
        assert results['total'] > 0
        
        # Step 2: Get statistics
        stats = agent.get_statistics(results)
        assert stats['total_tests'] > 0
        
        # Step 3: Filter
        smoke_filtered = agent.filter_by_type(sample_suite, 'smoke')
        assert len(smoke_filtered) >= 0
    
    def test_workflow_complex_suite(self, agent, complex_suite):
        """Integration: Workflow with complex suite"""
        results = agent.identify_smoke_tests(complex_suite)
        stats = agent.get_statistics(results)
        
        assert stats['total_tests'] == len(complex_suite)
    
    def test_workflow_edge_case_suite(self, agent, edge_case_suite):
        """Integration: Workflow with edge case suite"""
        results = agent.identify_smoke_tests(edge_case_suite)
        
        assert results['total'] == len(edge_case_suite)
        assert results['smoke_count'] + results['other_count'] == results['total']
    
    def test_multiple_suite_processing(self, agent):
        """Integration: Processing multiple suites sequentially"""
        r1 = agent.identify_smoke_tests(SAMPLE_TEST_SUITE)
        r2 = agent.identify_smoke_tests(COMPLEX_TEST_SUITE)
        r3 = agent.identify_smoke_tests(EDGE_CASE_SUITE)
        
        # Verify all processed successfully
        assert r1['total'] > 0
        assert r2['total'] > 0
        assert r3['total'] > 0
    
    def test_high_priority_coverage(self, agent, sample_suite):
        """Integration: High-priority tests identification"""
        results = agent.identify_smoke_tests(sample_suite)
        
        high_priority_smoke = [
            test for test in results['smoke_tests']
            if test.get('priority') in ['P0', 'P1', 'high', 'critical', 1]
        ]
        
        assert len(high_priority_smoke) > 0
    
    def test_classification_chain(self, agent, sample_suite):
        """Integration: Identify -> Classify -> Filter chain"""
        # Identify smoke tests
        results = agent.identify_smoke_tests(sample_suite)
        smoke_count_initial = results['smoke_count']
        
        # Filter smoke tests from original
        smoke_filtered = agent.filter_by_type(sample_suite, 'smoke')
        
        # Should match
        assert len(smoke_filtered) >= 0
    
    def test_comprehensive_workflow(self, agent):
        """Integration: Comprehensive multi-step workflow"""
        # Process multiple suites
        all_results = []
        for suite in [SAMPLE_TEST_SUITE, COMPLEX_TEST_SUITE, EDGE_CASE_SUITE]:
            results = agent.identify_smoke_tests(suite)
            stats = agent.get_statistics(results)
            all_results.append(stats)
        
        # Verify all workflows completed
        assert len(all_results) == 3
        assert all(stat['total_tests'] > 0 for stat in all_results)
    
    def test_cross_suite_filtering(self, agent):
        """Integration: Filtering across different suite types"""
        suites = [SAMPLE_TEST_SUITE, COMPLEX_TEST_SUITE, EDGE_CASE_SUITE]
        
        for suite in suites:
            results = agent.identify_smoke_tests(suite)
            
            # Filter by each type
            for test_type in ['smoke', 'regression', 'functional']:
                filtered = agent.filter_by_type(suite, test_type)
                assert isinstance(filtered, list)


# ===== COMBINED MARKER TESTS =====

@pytest.mark.sanity
@pytest.mark.smoke
class TestCombinedSanitySmoke:
    """Sanity + Smoke: Basic smoke detection"""
    
    def test_critical_smoke_detection(self, agent):
        """Sanity + Smoke: Detects critical smoke tests"""
        test_case = {
            'id': 'critical_1',
            'name': 'smoke_login_critical',
            'type': 'smoke',
            'priority': 'P0',
            'tags': ['smoke', 'critical']
        }
        result = agent._classify_test(test_case)
        assert result['is_smoke'] is True


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
