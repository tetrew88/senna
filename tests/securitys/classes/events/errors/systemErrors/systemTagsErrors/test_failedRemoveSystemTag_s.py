"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedRemoveSystemTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSystemTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSystemTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSystemTag
    target = SystemTarget()
