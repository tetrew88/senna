"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.scenarioActionAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionAccessDenied
    target = ScenarioActionTarget()
