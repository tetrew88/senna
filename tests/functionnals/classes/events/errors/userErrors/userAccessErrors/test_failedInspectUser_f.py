"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedInspectUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectUser
    target = UserTarget()
