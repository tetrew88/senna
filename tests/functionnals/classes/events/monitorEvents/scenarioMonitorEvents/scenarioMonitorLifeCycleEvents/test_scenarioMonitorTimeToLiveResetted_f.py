"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTimeToLiveResetted
    target = ScenarioMonitorTarget()
