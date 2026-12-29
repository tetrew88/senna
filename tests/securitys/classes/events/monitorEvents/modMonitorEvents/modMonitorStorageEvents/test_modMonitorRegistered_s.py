"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorRegistered
    target = ModMonitorTarget()
