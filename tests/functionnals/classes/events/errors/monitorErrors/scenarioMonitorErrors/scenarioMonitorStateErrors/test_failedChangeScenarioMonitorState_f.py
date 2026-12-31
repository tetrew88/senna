"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioMonitorState
    target = ScenarioMonitorTarget()
