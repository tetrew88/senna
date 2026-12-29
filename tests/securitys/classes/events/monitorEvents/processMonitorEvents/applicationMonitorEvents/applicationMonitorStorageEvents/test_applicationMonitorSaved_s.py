"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorSaved
    target = ApplicationMonitorTarget()
