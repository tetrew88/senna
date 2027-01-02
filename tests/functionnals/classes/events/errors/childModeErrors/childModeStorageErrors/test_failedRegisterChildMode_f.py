"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedRegisterChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterChildMode
    target = ChildModeTarget()
