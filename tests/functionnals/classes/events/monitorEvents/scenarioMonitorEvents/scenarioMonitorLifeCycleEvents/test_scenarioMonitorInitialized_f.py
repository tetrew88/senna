"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorInitialized
    target = ScenarioMonitorTarget()
