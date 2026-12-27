"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedDeserializeSystemStockage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSystemStockage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSystemStockage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSystemStockage
    target = SystemStockageTarget()
