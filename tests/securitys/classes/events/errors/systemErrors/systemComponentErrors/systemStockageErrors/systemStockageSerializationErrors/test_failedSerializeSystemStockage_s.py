"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedSerializeSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSystemStockage
    target = SystemStockageTarget()
