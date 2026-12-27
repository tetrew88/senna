"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStateChanged
    target = ProcessMonitorTarget()
