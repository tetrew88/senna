"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.scenarioMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTagsError
    target = ScenarioMonitorTarget()
