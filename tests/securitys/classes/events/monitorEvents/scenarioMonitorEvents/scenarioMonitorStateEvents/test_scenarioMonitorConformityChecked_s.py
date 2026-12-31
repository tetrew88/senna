"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorConformityChecked
    target = ScenarioMonitorTarget()
