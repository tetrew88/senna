"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCreateChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateChildMode
    target = ChildModeTarget()
