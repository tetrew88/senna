"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMessageEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMessageEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMessageEquality
    target = MessageTarget()
