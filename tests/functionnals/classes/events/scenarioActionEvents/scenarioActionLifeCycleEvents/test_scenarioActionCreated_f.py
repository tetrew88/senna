"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionCreated
    target = ScenarioActionTarget()
