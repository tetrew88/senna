"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedUnregisterElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterElementStorage
    target = ElementStorageTarget()