"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorInspected
    target = ScenarioMonitorTarget()
