"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemDeserialized
    target = OperatingSystemTarget()
