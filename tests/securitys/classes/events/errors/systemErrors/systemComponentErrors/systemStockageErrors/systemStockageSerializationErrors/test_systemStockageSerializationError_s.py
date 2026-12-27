"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.systemStockageSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageSerializationError
    target = SystemStockageTarget()
