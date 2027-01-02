"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonPriority
    target = PersonTarget()
