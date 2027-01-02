"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedRemovePersonAccessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemovePersonAccessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemovePersonAccessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemovePersonAccessTag
    target = PersonAccessTarget()
