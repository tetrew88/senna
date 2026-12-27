"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedInitializeSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSystemComponent
    target = SystemComponentTarget()
