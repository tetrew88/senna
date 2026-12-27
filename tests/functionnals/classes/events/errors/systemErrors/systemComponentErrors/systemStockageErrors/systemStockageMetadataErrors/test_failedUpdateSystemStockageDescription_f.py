"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageDescription
    target = SystemStockageTarget()
