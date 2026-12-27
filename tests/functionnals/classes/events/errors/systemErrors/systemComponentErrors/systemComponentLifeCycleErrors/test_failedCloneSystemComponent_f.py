"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCloneSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSystemComponent
    target = SystemComponentTarget()
