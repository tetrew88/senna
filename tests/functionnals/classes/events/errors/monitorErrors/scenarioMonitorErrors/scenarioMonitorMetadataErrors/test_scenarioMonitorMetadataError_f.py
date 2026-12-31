"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.scenarioMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorMetadataError
    target = ScenarioMonitorTarget()
