"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionDisabled
    target = ScenarioActionTarget()
