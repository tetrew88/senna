"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedRefreshSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshSystemComponent
    target = SystemComponentTarget()
