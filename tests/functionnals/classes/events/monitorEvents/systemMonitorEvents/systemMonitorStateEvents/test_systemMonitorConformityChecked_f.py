"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorConformityChecked
    target = SystemMonitorTarget()
