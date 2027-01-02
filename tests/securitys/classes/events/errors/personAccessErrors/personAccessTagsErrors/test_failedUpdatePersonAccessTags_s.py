"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedUpdatePersonAccessTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessTags
    target = PersonAccessTarget()
