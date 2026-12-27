"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.messageComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageComparisonError
    target = MessageTarget()
