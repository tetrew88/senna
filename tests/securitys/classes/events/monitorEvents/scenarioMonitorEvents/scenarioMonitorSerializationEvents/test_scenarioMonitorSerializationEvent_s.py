"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorSerializationEvent
    target = ScenarioMonitorTarget()
