"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorUnlockedError
    target = ScenarioMonitorTarget()
