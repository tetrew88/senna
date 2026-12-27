"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMessageDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMessageDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMessageDiff
    target = MessageTarget()
