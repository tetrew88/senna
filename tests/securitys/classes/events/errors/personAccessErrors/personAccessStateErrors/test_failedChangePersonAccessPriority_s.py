"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedChangePersonAccessPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAccessPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAccessPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAccessPriority
    target = PersonAccessTarget()
