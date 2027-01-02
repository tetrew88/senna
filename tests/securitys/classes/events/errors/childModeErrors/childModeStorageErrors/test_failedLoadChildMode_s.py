"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedLoadChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadChildMode
    target = ChildModeTarget()
