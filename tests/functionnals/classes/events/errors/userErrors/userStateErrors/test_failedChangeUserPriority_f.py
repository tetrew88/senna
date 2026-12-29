"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserPriority
    target = UserTarget()
