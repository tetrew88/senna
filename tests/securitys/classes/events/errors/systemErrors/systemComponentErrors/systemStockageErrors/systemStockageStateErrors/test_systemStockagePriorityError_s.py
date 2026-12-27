"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockagePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockagePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockagePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockagePriorityError
    target = SystemStockageTarget()
