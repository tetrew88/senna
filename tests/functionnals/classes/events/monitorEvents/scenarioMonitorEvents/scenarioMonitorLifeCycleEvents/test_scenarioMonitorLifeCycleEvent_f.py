"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorLifeCycleEvent
    target = ScenarioMonitorTarget()
