"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedDeserializePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePersonAccess
    target = PersonAccessTarget()
