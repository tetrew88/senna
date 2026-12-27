"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedActivateSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSystemComponent
    target = SystemComponentTarget()
