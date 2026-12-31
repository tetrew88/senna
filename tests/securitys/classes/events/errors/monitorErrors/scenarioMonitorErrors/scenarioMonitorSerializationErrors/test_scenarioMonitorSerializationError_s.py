"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.scenarioMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorSerializationError
    target = ScenarioMonitorTarget()
