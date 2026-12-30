"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedActivateElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateElementStorage
    target = ElementStorageTarget()