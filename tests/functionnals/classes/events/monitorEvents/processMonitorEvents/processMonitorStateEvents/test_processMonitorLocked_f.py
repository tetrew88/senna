"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorLocked
    target = ProcessMonitorTarget()
