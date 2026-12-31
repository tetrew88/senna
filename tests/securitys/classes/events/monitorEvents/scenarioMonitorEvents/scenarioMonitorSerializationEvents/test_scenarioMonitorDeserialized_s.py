"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorDeserialized
    target = ScenarioMonitorTarget()
