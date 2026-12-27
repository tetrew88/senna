"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeClassPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeClassPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeClassPriority
    target = MainClassTarget()
