"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedActivateSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSystemComponent
    target = SystemComponentTarget()
