"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.scenarioMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorComparisonError
    target = ScenarioMonitorTarget()
