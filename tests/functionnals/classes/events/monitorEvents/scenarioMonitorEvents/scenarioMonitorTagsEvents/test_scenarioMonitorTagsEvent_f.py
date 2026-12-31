"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTagsEvent
    target = ScenarioMonitorTarget()
