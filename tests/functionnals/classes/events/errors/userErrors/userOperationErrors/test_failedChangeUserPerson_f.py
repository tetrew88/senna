"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserPerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserPerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserPerson
    target = UserTarget()
