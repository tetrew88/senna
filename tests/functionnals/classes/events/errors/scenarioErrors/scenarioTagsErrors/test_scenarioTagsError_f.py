"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.scenarioTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTagsError
    target = ScenarioTarget()
