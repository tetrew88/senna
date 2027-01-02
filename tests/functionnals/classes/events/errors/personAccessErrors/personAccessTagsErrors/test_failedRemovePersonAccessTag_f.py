"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedRemovePersonAccessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemovePersonAccessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemovePersonAccessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemovePersonAccessTag
    target = PersonAccessTarget()
