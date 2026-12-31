"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTagsUpdated
    target = ScenarioTarget()
