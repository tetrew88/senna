"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedUpdatePersonAccessTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessTags
    target = PersonAccessTarget()
