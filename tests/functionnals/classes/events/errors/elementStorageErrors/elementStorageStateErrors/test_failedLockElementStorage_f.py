"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedLockElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockElementStorage
    target = ElementStorageTarget()