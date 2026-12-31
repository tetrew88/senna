"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorCreated
    target = ScenarioMonitorTarget()
