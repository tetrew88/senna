"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCreateSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSystemComponent
    target = SystemComponentTarget()
