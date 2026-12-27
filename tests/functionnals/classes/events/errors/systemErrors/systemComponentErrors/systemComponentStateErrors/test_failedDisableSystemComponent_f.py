"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedDisableSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSystemComponent
    target = SystemComponentTarget()
