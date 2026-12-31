"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorPriorityChanged
    target = ScenarioMonitorTarget()
