"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorChecksumVerified
    target = ApplicationMonitorTarget()
