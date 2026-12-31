"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioMonitorSourceName
    target = ScenarioMonitorTarget()
