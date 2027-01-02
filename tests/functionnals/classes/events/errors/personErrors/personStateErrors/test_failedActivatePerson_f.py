"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedActivatePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePerson
    target = PersonTarget()
