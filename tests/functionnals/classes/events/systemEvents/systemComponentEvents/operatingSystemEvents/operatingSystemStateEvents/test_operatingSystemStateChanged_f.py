"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemStateChanged
    target = OperatingSystemTarget()
