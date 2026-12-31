"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionModificationDenied
    target = ScenarioActionTarget()
