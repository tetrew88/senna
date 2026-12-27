"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorLocked
    target = MonitorTarget()
