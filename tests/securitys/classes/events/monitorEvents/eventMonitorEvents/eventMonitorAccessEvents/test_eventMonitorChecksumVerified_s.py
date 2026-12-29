"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorChecksumVerified
    target = EventMonitorTarget()
