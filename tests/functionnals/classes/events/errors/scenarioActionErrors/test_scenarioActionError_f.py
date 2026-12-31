"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionError
    target = ScenarioActionTarget()
