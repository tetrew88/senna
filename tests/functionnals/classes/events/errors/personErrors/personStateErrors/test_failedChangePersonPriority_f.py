"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonPriority
    target = PersonTarget()
