"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemMetadataEvent
    target = OperatingSystemTarget()
