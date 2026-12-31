"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioRegistered
    target = ScenarioTarget()
