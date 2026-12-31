"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedUpdateScenarioMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioMonitorTags
    target = ScenarioMonitorTarget()
