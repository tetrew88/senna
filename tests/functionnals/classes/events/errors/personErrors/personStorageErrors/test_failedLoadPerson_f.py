"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedLoadPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPerson
    target = PersonTarget()
