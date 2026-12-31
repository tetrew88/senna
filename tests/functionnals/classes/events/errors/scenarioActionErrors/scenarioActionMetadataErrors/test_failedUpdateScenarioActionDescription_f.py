"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioActionDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioActionDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioActionDescription
    target = ScenarioActionTarget()
