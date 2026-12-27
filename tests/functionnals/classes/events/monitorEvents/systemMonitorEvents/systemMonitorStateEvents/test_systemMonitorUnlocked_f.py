"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorUnlocked
    target = SystemMonitorTarget()
