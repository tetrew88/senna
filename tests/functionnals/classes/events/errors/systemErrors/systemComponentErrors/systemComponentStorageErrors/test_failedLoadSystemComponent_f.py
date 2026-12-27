"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedLoadSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSystemComponent
    target = SystemComponentTarget()
