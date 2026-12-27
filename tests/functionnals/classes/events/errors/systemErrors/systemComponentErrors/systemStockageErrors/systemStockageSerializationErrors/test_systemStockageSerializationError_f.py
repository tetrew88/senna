"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.systemStockageSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageSerializationError
    target = SystemStockageTarget()
