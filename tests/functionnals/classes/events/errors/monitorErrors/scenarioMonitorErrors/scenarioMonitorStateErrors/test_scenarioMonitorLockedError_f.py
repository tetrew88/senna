"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorLockedError
    target = ScenarioMonitorTarget()
