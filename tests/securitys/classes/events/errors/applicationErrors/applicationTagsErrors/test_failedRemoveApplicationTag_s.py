"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedRemoveApplicationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveApplicationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveApplicationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveApplicationTag
    target = ApplicationTarget()
