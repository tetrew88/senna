"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionDeserialized
    target = ScenarioActionTarget()
