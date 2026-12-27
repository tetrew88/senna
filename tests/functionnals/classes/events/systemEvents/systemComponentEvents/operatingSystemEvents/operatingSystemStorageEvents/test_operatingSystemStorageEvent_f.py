"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemStorageEvent
    target = OperatingSystemTarget()
