"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedCheckPersonConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonConformity
    target = PersonTarget()
