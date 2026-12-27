"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStateChanged
    target = SystemMonitorTarget()
