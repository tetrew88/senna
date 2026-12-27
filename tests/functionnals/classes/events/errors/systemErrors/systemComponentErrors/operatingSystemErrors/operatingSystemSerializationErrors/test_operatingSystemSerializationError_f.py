"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.operatingSystemSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemSerializationError
    target = OperatingSystemTarget()
