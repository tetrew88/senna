"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemInitialized
    target = OperatingSystemTarget()
