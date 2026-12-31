"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTagAdded
    target = ScenarioMonitorTarget()
