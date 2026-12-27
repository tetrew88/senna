"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorUnlocked
    target = MonitorTarget()
