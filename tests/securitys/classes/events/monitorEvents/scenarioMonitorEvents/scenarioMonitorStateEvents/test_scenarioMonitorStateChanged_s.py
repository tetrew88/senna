"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStateChanged
    target = ScenarioMonitorTarget()
