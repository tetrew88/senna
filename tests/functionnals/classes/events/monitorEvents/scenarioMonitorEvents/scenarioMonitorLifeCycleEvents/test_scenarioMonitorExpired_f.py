"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorExpired
    target = ScenarioMonitorTarget()
