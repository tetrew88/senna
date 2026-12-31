"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorSerializationEvent
    target = ScenarioMonitorTarget()
