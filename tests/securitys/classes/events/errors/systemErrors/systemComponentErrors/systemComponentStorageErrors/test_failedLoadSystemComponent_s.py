"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedLoadSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSystemComponent
    target = SystemComponentTarget()
