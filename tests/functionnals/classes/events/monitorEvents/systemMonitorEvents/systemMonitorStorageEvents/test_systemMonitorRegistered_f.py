"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorRegistered
    target = SystemMonitorTarget()
