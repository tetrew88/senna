"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedActivateScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateScenario
    target = ScenarioTarget()
