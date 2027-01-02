"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedSerializePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePersonAccess
    target = PersonAccessTarget()
