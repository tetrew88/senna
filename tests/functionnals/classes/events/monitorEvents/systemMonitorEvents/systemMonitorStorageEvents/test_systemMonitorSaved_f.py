"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorSaved
    target = SystemMonitorTarget()
