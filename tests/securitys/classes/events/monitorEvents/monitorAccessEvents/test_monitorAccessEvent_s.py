"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorAccessEvent
    target = MonitorTarget()
