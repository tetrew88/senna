"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorSerialized
    target = ScenarioMonitorTarget()
