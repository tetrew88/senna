"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedCheckScenarioConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioConformity
    target = ScenarioTarget()
