"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.busSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSerializationError
    target = BusTarget()
