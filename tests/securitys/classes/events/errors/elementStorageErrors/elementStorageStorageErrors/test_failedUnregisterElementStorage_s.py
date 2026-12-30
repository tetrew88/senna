"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedUnregisterElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterElementStorage
    target = ElementStorageTarget()