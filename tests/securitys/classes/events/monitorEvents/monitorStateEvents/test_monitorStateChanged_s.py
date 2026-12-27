"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStateChanged
    target = MonitorTarget()
