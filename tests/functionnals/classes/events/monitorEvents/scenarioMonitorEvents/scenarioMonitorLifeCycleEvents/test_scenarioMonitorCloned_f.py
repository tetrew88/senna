"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorCloned
    target = ScenarioMonitorTarget()
