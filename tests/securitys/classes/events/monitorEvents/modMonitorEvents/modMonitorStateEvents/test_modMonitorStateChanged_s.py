"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStateChanged
    target = ModMonitorTarget()
