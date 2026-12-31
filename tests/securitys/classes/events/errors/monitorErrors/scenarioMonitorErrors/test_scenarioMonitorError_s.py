"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorError
    target = ScenarioMonitorTarget()
