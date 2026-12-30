"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedLoadElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadElementStorage
    target = ElementStorageTarget()