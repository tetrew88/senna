"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemMetadataEvent
    target = OperatingSystemTarget()
