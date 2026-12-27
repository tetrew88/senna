"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageIdentity
    target = SystemStockageTarget()
