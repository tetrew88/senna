"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorRegistered
    target = MonitorTarget()
