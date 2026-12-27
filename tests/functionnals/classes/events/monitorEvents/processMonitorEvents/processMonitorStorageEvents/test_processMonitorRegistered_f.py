"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorRegistered
    target = ProcessMonitorTarget()
