"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedRegisterSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSystemComponent
    target = SystemComponentTarget()
