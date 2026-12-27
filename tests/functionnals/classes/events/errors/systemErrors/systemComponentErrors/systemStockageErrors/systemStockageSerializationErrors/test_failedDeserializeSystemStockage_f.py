"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedDeserializeSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSystemStockage
    target = SystemStockageTarget()
