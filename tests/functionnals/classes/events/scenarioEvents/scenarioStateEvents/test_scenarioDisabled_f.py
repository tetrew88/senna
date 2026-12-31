"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioDisabled
    target = ScenarioTarget()
