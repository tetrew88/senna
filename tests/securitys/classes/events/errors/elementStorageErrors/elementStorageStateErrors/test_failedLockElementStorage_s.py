"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedLockElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockElementStorage
    target = ElementStorageTarget()