"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorLocked
    target = SystemMonitorTarget()
