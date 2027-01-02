"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedUnregisterPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterPerson
    target = PersonTarget()
