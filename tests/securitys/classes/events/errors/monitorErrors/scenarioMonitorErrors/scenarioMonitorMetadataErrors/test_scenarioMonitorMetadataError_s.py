"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.scenarioMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorMetadataError
    target = ScenarioMonitorTarget()
