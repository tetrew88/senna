"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStopped
    target = ScenarioMonitorTarget()
