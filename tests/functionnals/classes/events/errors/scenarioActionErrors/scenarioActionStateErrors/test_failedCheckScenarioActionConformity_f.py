"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedCheckScenarioActionConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioActionConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioActionConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioActionConformity
    target = ScenarioActionTarget()
