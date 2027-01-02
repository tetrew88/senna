"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessIdentity
    target = PersonAccessTarget()
