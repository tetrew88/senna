"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedRegisterElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterElementStorage
    target = ElementStorageTarget()