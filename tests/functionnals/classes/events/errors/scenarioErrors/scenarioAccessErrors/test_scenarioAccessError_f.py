"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioAccessError
    target = ScenarioTarget()
