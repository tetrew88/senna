"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserRights import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserRights_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserRights

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserRights
    target = UserTarget()
