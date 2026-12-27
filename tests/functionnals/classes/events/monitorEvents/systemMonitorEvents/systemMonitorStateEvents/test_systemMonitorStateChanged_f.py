"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStateChanged
    target = SystemMonitorTarget()
