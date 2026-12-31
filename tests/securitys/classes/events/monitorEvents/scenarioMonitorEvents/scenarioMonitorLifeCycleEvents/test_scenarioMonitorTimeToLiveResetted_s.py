"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorTimeToLiveResetted
    target = ScenarioMonitorTarget()
