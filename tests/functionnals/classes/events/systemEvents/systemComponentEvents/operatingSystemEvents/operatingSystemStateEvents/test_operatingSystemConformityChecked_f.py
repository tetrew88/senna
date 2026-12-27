"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemConformityChecked
    target = OperatingSystemTarget()
