"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageIdentity
    target = SystemStockageTarget()
