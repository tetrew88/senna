"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStateEvent
    target = ScenarioMonitorTarget()
