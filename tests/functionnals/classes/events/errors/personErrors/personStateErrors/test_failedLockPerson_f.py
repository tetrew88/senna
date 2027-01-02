"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedLockPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPerson
    target = PersonTarget()
