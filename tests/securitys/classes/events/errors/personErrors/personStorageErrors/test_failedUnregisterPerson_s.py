"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedUnregisterPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPerson
    target = PersonTarget()
