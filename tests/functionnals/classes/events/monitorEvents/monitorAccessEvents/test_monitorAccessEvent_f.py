"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorAccessEvent
    target = MonitorTarget()
