"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStorageEvent
    target = ModMonitorTarget()
