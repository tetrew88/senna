"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedAddPersonAccessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPersonAccessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPersonAccessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPersonAccessTag
    target = PersonAccessTarget()
