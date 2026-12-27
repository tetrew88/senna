"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemUnregistered
    target = OperatingSystemTarget()
