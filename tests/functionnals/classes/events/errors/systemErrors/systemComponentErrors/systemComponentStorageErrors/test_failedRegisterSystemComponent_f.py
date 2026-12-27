"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedRegisterSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSystemComponent
    target = SystemComponentTarget()
