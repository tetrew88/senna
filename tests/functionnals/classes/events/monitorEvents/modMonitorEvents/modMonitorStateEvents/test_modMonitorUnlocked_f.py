"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorUnlocked
    target = ModMonitorTarget()
