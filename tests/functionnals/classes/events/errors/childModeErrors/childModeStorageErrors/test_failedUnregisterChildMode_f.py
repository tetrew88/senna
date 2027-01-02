"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedUnregisterChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterChildMode
    target = ChildModeTarget()
