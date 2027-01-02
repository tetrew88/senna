"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedActivatePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivatePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivatePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivatePerson
    target = PersonTarget()
