"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStorageEvent
    target = MonitorTarget()
