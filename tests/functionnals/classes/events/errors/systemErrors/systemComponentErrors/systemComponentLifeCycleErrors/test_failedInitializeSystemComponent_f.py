"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedInitializeSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSystemComponent
    target = SystemComponentTarget()
