"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionIdentityUpdated
    target = ScenarioActionTarget()
