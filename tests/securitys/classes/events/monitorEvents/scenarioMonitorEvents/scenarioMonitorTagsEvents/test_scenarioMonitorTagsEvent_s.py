"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTagsEvent
    target = ScenarioMonitorTarget()
