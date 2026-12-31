"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioSerialized
    target = ScenarioTarget()
