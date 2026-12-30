"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedActivateElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateElementStorage
    target = ElementStorageTarget()