"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemSerialized
    target = OperatingSystemTarget()
