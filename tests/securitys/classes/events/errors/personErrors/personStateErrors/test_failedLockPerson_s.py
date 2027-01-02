"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedLockPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockPerson
    target = PersonTarget()
