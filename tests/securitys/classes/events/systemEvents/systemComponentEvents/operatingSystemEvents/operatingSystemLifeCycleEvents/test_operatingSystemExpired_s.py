"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemExpired
    target = OperatingSystemTarget()
