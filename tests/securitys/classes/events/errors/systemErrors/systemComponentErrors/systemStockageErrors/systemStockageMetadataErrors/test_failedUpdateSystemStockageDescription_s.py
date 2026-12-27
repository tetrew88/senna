"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageDescription
    target = SystemStockageTarget()
