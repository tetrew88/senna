"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorCloned
    target = ScenarioMonitorTarget()
