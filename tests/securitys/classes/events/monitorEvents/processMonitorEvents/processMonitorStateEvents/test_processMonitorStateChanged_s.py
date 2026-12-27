"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStateChanged
    target = ProcessMonitorTarget()
