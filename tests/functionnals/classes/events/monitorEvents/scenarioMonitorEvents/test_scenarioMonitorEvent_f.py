"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorEvent
    target = ScenarioMonitorTarget()
