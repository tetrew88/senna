"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStateChanged
    target = ModMonitorTarget()
