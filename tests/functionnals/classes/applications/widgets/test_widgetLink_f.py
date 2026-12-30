"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetLink_f(WidgetTests, unittest.TestCase):
    """
        functional testing class of the WidgetLink

            test scenarios:
                1. A daughter works in the background until the request to stop
    """

    def test_scenario_background(self):
        class Counter(WidgetLink):
            count = 0

            def run(self, stopRequest):
                while stopRequest.wait(0.01) == False:
                    self.count += 1

        counter = Counter(readOnly=False)
        assert counter.start() == True
        assert self.wait_until(lambda: counter.count > 3) == True
        assert counter.stop() == True
        assert counter.is_started() == False
