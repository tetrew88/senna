"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionPriorityError
    target = ScenarioActionTarget()
