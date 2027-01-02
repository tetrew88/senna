"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedDisablePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePerson
    target = PersonTarget()
