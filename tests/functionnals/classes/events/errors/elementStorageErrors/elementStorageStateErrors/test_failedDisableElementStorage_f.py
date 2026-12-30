"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedDisableElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableElementStorage
    target = ElementStorageTarget()