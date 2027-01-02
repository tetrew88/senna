"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedSaveChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveChildMode
    target = ChildModeTarget()
