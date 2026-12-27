"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.ramSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamSerializationError
    target = RamTarget()
