"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedCheckPersonAccessConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAccessConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAccessConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAccessConformity
    target = PersonAccessTarget()
