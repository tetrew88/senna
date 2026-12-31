"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionAdded
    target = ScenarioTarget()
