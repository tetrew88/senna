"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedDeserializePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePerson
    target = PersonTarget()
