"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedAddSystemTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSystemTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSystemTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSystemTag
    target = SystemTarget()
