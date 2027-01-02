"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedInspectPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPerson
    target = PersonTarget()
