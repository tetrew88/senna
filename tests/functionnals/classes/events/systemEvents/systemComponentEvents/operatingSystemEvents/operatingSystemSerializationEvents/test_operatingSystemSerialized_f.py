"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemSerialized
    target = OperatingSystemTarget()
