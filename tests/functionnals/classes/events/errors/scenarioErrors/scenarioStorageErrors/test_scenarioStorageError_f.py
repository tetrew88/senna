"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.scenarioStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStorageError
    target = ScenarioTarget()
