"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioMonitorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioMonitorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioMonitorExtraData
    target = ScenarioMonitorTarget()
