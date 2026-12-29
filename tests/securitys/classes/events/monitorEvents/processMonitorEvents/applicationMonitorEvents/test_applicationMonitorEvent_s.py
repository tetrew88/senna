"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorEvent
    target = ApplicationMonitorTarget()
