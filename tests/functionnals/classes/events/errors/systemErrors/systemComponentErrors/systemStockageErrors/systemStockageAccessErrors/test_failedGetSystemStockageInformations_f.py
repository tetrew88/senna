"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedGetSystemStockageInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSystemStockageInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSystemStockageInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetSystemStockageInformations
    target = SystemStockageTarget()
