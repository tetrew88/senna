"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorSourceNameUpdated
    target = ScenarioMonitorTarget()
