"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTagsUpdated
    target = ScenarioMonitorTarget()
