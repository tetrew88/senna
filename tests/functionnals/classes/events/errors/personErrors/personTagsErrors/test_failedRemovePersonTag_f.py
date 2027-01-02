"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedRemovePersonTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemovePersonTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemovePersonTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemovePersonTag
    target = PersonTarget()
