"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedDisableSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSystemComponent
    target = SystemComponentTarget()
