"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorUnlockedError
    target = ScenarioMonitorTarget()
