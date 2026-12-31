"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionActivated
    target = ScenarioActionTarget()
