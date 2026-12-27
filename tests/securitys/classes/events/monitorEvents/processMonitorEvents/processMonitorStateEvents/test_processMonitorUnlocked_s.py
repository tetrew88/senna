"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorUnlocked
    target = ProcessMonitorTarget()
