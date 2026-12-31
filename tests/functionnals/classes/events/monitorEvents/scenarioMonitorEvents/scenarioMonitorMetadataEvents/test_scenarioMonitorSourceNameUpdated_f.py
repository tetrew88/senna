"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorSourceNameUpdated
    target = ScenarioMonitorTarget()
