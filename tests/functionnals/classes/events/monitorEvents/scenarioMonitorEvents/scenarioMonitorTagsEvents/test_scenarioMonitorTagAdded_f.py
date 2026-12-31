"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTagAdded
    target = ScenarioMonitorTarget()
