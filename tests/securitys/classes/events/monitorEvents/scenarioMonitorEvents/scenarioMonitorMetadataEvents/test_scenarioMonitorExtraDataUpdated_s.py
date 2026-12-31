"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorExtraDataUpdated
    target = ScenarioMonitorTarget()
