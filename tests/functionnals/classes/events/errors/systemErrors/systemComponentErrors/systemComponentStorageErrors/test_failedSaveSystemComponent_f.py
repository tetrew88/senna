"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedSaveSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSystemComponent
    target = SystemComponentTarget()
