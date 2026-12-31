"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorIdentityUpdated
    target = ScenarioMonitorTarget()
