"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponent
    target = SystemComponentTarget()
