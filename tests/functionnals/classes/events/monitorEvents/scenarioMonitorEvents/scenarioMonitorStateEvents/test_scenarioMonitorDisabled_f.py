"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorDisabled
    target = ScenarioMonitorTarget()
