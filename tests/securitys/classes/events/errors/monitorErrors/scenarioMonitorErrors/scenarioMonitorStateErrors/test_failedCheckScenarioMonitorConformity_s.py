"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedCheckScenarioMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioMonitorConformity
    target = ScenarioMonitorTarget()
