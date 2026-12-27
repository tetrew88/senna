"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorUnregistered
    target = ProcessMonitorTarget()
