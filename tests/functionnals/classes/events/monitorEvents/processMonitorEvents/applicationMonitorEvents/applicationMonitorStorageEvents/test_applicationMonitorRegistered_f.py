"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorRegistered
    target = ApplicationMonitorTarget()
