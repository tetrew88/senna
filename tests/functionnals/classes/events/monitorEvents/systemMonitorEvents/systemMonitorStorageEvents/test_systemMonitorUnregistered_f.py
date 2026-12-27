"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorUnregistered
    target = SystemMonitorTarget()
