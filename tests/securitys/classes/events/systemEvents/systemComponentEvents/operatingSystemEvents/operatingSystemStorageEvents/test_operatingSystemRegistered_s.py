"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemRegistered
    target = OperatingSystemTarget()
