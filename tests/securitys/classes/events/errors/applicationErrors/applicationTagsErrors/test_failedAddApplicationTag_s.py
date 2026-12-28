"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedAddApplicationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddApplicationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddApplicationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddApplicationTag
    target = ApplicationTarget()
