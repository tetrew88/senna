"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMessageEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMessageEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMessageEquality
    target = MessageTarget()
