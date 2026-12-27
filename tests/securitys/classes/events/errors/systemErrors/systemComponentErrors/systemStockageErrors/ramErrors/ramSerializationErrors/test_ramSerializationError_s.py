"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.ramSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamSerializationError
    target = RamTarget()
