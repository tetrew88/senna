"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorExtraDataUpdated
    target = ScenarioMonitorTarget()
