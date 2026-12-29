"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedInspectUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectUser
    target = UserTarget()
