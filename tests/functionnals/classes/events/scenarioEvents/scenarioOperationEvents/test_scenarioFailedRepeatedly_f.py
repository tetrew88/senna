"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioFailedRepeatedly import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioFailedRepeatedly_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioFailedRepeatedly

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioFailedRepeatedly
    target = ScenarioTarget()
