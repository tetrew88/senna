"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioLoaded
    target = ScenarioTarget()
