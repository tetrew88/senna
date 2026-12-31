"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioFailedRepeatedly import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioFailedRepeatedly_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioFailedRepeatedly

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioFailedRepeatedly
    target = ScenarioTarget()
