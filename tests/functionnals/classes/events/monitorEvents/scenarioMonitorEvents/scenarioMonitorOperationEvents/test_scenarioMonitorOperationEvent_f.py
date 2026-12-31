"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorOperationEvent
    target = ScenarioMonitorTarget()
