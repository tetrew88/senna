"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerIdentityUpdated
    target = ScenarioTriggerTarget()
