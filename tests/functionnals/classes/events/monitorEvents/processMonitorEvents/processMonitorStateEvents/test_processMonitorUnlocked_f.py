"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorUnlocked
    target = ProcessMonitorTarget()
