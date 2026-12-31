"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTagRemoved
    target = ScenarioMonitorTarget()
