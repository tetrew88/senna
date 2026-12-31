"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActivated
    target = ScenarioTarget()
