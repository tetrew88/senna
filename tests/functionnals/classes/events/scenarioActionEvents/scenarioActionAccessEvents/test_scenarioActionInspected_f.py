"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionInspected
    target = ScenarioActionTarget()
