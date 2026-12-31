"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorNotConform
    target = ScenarioMonitorTarget()
