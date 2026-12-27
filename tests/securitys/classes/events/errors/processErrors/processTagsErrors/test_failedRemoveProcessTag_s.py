"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedRemoveProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProcessTag
    target = ProcessTarget()
