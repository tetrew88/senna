"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorPriorityChanged
    target = ScenarioMonitorTarget()
