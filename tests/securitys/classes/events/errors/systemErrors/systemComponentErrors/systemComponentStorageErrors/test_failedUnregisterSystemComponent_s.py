"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedUnregisterSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSystemComponent
    target = SystemComponentTarget()
