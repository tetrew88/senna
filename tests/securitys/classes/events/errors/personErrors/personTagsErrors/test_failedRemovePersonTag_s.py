"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedRemovePersonTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemovePersonTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemovePersonTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemovePersonTag
    target = PersonTarget()
