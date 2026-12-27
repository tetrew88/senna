"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorLocked
    target = ProcessMonitorTarget()
