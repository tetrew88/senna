"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedUnlockElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockElementStorage
    target = ElementStorageTarget()