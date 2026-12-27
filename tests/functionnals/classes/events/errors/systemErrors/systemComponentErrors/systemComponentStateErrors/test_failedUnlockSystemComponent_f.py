"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedUnlockSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSystemComponent
    target = SystemComponentTarget()
