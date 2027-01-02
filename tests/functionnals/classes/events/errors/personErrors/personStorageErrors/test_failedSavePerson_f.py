"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedSavePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePerson
    target = PersonTarget()
