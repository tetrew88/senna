"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorSaved
    target = ModMonitorTarget()
