"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedCheckClassConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckClassConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckClassConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckClassConformity
    target = MainClassTarget()
