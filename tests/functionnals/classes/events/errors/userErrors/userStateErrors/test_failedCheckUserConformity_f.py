"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedCheckUserConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserConformity
    target = UserTarget()
