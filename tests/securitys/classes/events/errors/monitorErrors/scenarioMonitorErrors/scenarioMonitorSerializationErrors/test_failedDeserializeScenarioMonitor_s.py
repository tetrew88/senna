"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.failedDeserializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeScenarioMonitor
    target = ScenarioMonitorTarget()
