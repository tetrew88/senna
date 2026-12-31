"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioSaved
    target = ScenarioTarget()
