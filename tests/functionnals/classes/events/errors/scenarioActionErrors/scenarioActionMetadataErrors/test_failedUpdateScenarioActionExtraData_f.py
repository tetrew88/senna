"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioActionExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioActionExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioActionExtraData
    target = ScenarioActionTarget()
