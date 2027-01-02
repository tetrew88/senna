"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedCheckPersonAccessConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAccessConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAccessConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAccessConformity
    target = PersonAccessTarget()
