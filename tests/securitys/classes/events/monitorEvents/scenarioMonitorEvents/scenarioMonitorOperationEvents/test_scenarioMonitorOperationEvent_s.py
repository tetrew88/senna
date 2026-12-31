"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorOperationEvent
    target = ScenarioMonitorTarget()
