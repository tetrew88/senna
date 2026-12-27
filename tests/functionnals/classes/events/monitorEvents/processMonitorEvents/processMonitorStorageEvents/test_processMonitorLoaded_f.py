"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorLoaded
    target = ProcessMonitorTarget()
