"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedRegisterPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPerson
    target = PersonTarget()
