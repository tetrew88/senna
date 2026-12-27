"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorSaved
    target = MonitorTarget()
