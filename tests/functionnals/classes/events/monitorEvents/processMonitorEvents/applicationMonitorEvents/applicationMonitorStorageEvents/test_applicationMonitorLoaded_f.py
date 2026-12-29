"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorLoaded
    target = ApplicationMonitorTarget()
