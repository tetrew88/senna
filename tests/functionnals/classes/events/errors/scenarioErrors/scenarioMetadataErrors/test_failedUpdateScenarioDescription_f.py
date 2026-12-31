"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioDescription
    target = ScenarioTarget()
