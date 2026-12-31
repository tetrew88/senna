"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.scenarioMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStorageError
    target = ScenarioMonitorTarget()
