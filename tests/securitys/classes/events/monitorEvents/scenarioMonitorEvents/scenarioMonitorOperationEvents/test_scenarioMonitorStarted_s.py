"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStarted
    target = ScenarioMonitorTarget()
