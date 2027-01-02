"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedSerializePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePersonAccess
    target = PersonAccessTarget()
