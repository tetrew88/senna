"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedSerializePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePerson
    target = PersonTarget()
