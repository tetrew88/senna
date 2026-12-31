"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.scenarioMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStorageError
    target = ScenarioMonitorTarget()
