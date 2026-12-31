"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorInactiveError
    target = ScenarioMonitorTarget()
