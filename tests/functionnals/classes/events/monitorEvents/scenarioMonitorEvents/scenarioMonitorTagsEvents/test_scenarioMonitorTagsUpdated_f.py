"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTagsUpdated
    target = ScenarioMonitorTarget()
