"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorEvent
    target = MonitorTarget()
