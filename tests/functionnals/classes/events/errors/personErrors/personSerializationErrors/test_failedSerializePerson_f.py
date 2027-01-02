"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedSerializePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePerson
    target = PersonTarget()
