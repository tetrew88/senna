"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedUnlockPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockPerson
    target = PersonTarget()
