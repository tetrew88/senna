"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedUpdateScenarioMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioMonitorTags
    target = ScenarioMonitorTarget()
