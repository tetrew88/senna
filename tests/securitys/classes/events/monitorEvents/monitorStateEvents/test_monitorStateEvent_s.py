"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStateEvent
    target = MonitorTarget()
