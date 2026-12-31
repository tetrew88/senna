"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioMonitorSourceName
    target = ScenarioMonitorTarget()
