"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioActionSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioActionSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioActionSourceName
    target = ScenarioActionTarget()
