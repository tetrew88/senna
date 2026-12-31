"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.scenarioMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorComparisonError
    target = ScenarioMonitorTarget()
