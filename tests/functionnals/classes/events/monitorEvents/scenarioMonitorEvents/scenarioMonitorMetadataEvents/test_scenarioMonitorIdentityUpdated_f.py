"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorIdentityUpdated
    target = ScenarioMonitorTarget()
