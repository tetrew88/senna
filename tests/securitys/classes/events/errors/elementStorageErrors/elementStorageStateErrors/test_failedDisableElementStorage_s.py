"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedDisableElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableElementStorage
    target = ElementStorageTarget()