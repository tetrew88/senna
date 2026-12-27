"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedCheckClassConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckClassConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckClassConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckClassConformity
    target = MainClassTarget()
