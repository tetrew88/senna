"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorEvent
    target = ModMonitorTarget()
