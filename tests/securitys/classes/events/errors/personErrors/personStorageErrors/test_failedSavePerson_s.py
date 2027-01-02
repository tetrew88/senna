"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedSavePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePerson
    target = PersonTarget()
