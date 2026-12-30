"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedUnlockElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockElementStorage
    target = ElementStorageTarget()