"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorLocked
    target = MonitorTarget()
