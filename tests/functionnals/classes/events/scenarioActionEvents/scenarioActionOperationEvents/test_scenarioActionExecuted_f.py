"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionExecuted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionExecuted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionExecuted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionExecuted
    target = ScenarioActionTarget()
