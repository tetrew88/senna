"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.failedSerializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeScenarioMonitor
    target = ScenarioMonitorTarget()
