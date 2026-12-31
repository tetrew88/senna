"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioDeserialized
    target = ScenarioTarget()
