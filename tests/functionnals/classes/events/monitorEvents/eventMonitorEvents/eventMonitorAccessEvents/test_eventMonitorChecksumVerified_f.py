"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorChecksumVerified
    target = EventMonitorTarget()
