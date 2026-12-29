"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorLocked
    target = ModMonitorTarget()
