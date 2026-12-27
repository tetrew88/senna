"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedLockSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSystemComponent
    target = SystemComponentTarget()
