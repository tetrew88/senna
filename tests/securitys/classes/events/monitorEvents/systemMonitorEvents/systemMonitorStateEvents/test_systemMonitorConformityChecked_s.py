"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorConformityChecked
    target = SystemMonitorTarget()
