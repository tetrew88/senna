"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemDeserialized
    target = OperatingSystemTarget()
