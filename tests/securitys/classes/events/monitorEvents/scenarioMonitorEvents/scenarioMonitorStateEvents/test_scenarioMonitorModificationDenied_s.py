"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorModificationDenied
    target = ScenarioMonitorTarget()
