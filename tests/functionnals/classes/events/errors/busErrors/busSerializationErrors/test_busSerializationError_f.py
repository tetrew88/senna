"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.busSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSerializationError
    target = BusTarget()
