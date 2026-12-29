"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorChecksumVerified
    target = ApplicationMonitorTarget()
