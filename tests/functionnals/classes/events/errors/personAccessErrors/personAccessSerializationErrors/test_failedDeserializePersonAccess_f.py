"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedDeserializePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePersonAccess
    target = PersonAccessTarget()
