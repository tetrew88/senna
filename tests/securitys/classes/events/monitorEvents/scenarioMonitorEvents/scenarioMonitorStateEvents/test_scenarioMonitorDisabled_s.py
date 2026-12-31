"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorDisabled
    target = ScenarioMonitorTarget()
