"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedInspectPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPerson
    target = PersonTarget()
