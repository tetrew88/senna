"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessIdentity
    target = PersonAccessTarget()
