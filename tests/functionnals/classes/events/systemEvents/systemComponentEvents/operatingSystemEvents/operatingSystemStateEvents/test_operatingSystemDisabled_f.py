"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemDisabled
    target = OperatingSystemTarget()
