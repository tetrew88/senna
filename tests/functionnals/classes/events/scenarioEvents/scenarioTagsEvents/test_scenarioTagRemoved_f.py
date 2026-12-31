"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTagRemoved
    target = ScenarioTarget()
