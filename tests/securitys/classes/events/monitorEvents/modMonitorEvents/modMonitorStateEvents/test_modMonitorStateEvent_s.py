"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStateEvent
    target = ModMonitorTarget()
