"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioUnregistered
    target = ScenarioTarget()
