"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCloneSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSystemComponent
    target = SystemComponentTarget()
