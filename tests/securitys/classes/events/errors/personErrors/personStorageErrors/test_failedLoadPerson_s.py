"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedLoadPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPerson
    target = PersonTarget()
