"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioAccessDenied
    target = ScenarioTarget()
