"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioUpdated
    target = ScenarioTarget()
