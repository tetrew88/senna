"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemCloned
    target = OperatingSystemTarget()
