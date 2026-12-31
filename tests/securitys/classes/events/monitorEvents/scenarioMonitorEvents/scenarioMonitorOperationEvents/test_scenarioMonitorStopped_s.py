"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStopped
    target = ScenarioMonitorTarget()
