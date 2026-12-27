"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedLockSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSystemComponent
    target = SystemComponentTarget()
