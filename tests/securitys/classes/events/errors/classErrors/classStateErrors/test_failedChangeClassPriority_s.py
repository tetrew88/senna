"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeClassPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeClassPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeClassPriority
    target = MainClassTarget()
