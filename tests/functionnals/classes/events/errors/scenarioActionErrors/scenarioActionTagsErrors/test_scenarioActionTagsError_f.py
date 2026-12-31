"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.scenarioActionTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTagsError
    target = ScenarioActionTarget()
