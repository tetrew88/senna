"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserRights import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserRights_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserRights

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserRights
    target = UserTarget()
