"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedCheckSystemStockageConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemStockageConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemStockageConformity
    target = SystemStockageTarget()
