"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionSerialized
    target = ScenarioActionTarget()
