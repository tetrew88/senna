"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorPriorityChanged
    target = SystemMonitorTarget()
