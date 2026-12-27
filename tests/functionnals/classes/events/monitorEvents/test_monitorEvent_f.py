"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorEvent
    target = MonitorTarget()
