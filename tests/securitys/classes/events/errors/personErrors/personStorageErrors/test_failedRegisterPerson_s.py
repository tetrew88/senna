"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedRegisterPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPerson
    target = PersonTarget()
