"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorSaved
    target = ProcessMonitorTarget()
