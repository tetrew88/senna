"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorUnregistered
    target = ApplicationMonitorTarget()
