"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorUnregistered
    target = MonitorTarget()
