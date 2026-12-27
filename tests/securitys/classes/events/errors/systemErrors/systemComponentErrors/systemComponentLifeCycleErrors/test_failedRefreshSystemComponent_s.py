"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedRefreshSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshSystemComponent
    target = SystemComponentTarget()
