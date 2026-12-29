"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorSaved
    target = ApplicationMonitorTarget()
