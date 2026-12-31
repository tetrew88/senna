"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedCheckScenarioMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioMonitorConformity
    target = ScenarioMonitorTarget()
