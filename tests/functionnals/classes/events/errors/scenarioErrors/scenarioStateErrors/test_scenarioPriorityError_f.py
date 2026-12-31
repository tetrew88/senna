"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioPriorityError
    target = ScenarioTarget()
