"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemInspected
    target = OperatingSystemTarget()
