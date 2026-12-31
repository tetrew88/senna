"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.failedInspectScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectScenarioAction
    target = ScenarioActionTarget()
