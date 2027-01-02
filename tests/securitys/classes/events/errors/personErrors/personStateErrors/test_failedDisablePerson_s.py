"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedDisablePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePerson
    target = PersonTarget()
