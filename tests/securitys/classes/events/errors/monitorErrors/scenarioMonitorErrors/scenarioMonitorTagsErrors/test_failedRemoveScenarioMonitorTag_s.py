"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedRemoveScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioMonitorTag
    target = ScenarioMonitorTarget()
