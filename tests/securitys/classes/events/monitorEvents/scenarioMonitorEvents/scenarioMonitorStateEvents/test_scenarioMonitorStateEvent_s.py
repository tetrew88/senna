"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStateEvent
    target = ScenarioMonitorTarget()
