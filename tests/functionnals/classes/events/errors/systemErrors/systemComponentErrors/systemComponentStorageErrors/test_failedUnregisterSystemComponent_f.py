"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedUnregisterSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSystemComponent
    target = SystemComponentTarget()
