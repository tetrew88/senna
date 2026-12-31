"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerModificationDenied
    target = ScenarioTriggerTarget()
