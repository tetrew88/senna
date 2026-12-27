"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMessageDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMessageDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMessageDiff
    target = MessageTarget()
