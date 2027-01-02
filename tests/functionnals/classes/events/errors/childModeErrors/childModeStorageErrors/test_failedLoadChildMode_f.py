"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedLoadChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadChildMode
    target = ChildModeTarget()
