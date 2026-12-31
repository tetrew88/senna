"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioMonitorExtraData
    target = ScenarioMonitorTarget()
