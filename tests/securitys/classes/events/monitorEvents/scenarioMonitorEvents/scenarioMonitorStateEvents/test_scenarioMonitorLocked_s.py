"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorLocked
    target = ScenarioMonitorTarget()
