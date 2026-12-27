"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponent
    target = SystemComponentTarget()
