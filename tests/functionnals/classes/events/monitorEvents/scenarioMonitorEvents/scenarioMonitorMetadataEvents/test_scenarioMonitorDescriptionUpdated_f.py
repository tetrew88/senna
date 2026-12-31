"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorDescriptionUpdated
    target = ScenarioMonitorTarget()
