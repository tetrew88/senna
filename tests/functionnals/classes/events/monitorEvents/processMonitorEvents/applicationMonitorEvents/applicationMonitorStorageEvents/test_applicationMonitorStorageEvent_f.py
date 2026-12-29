"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStorageEvent
    target = ApplicationMonitorTarget()
