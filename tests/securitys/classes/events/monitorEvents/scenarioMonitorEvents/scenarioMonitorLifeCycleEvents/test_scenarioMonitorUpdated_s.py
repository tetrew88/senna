"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorUpdated
    target = ScenarioMonitorTarget()
