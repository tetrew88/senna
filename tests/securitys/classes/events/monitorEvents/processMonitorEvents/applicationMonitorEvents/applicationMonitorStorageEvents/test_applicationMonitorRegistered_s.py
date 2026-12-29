"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorRegistered
    target = ApplicationMonitorTarget()
