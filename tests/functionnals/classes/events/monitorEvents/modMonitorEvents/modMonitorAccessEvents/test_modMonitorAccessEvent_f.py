"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorAccessEvent
    target = ModMonitorTarget()
