"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorUnregistered
    target = ApplicationMonitorTarget()
