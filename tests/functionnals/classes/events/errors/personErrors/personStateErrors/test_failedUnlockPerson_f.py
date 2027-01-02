"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedUnlockPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPerson
    target = PersonTarget()
