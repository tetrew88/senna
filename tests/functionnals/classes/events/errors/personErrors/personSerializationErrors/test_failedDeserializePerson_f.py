"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedDeserializePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePerson
    target = PersonTarget()
