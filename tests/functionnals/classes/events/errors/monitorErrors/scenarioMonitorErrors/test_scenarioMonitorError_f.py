"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorError
    target = ScenarioMonitorTarget()
