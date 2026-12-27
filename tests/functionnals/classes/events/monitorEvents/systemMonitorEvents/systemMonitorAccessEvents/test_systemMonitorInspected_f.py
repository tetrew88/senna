"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorInspected
    target = SystemMonitorTarget()
