"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockagePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockagePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockagePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockagePriorityError
    target = SystemStockageTarget()
