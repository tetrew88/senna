"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedRegisterElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterElementStorage
    target = ElementStorageTarget()