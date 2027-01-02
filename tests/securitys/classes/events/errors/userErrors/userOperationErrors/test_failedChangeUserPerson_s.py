"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserPerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserPerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserPerson
    target = UserTarget()
