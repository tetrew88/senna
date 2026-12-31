"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTimeToLiveUpdated
    target = ScenarioMonitorTarget()
