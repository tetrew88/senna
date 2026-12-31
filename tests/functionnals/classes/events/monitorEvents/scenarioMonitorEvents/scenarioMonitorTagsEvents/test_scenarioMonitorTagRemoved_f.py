"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTagRemoved
    target = ScenarioMonitorTarget()
