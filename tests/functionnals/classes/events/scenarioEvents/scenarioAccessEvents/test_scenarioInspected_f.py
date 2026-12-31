"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioInspected
    target = ScenarioTarget()
