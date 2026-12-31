"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioMonitorDescription
    target = ScenarioMonitorTarget()
