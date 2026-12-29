"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorUnregistered
    target = ModMonitorTarget()
