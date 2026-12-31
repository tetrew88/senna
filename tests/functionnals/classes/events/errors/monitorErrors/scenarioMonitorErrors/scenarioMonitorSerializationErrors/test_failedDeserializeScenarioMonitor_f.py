"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.failedDeserializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeScenarioMonitor
    target = ScenarioMonitorTarget()
