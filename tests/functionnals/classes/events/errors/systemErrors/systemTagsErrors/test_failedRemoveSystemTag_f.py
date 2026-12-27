"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedRemoveSystemTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSystemTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSystemTag
    target = SystemTarget()
