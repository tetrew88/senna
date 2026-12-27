"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemStorageEvent
    target = OperatingSystemTarget()
