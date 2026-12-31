"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorCreated
    target = ScenarioMonitorTarget()
