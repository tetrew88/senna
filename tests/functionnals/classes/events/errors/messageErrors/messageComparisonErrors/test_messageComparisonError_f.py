"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.messageComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageComparisonError
    target = MessageTarget()
