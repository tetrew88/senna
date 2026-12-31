"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedAddScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioMonitorTag
    target = ScenarioMonitorTarget()
