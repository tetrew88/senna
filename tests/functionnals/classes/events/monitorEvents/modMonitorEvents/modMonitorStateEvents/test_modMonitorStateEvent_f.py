"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStateEvent
    target = ModMonitorTarget()
