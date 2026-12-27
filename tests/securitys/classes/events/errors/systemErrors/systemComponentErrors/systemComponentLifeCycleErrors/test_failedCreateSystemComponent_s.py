"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCreateSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSystemComponent
    target = SystemComponentTarget()
