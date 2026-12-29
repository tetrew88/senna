"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorLoaded
    target = ApplicationMonitorTarget()
