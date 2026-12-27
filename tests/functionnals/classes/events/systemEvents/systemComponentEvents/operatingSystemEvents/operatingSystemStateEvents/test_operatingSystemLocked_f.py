"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemLocked
    target = OperatingSystemTarget()
