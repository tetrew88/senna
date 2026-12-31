"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorAttributeNotConform
    target = ScenarioMonitorTarget()
