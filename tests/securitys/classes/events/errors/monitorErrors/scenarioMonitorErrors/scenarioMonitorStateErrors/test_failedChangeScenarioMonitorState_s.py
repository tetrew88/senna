"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioMonitorState
    target = ScenarioMonitorTarget()
