"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorUnlocked
    target = ScenarioMonitorTarget()
