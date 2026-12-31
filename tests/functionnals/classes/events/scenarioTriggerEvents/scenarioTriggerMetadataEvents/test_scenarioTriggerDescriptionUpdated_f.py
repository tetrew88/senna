"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerDescriptionUpdated
    target = ScenarioTriggerTarget()
