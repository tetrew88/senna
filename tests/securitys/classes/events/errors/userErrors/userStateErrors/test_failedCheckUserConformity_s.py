"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedCheckUserConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserConformity
    target = UserTarget()
