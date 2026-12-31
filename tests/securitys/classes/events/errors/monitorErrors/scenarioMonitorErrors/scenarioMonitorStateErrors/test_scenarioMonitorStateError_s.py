"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStateError
    target = ScenarioMonitorTarget()
