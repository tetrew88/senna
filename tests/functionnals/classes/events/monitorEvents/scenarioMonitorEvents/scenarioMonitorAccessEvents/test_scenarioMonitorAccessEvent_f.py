"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorAccessEvent
    target = ScenarioMonitorTarget()
