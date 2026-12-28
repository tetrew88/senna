"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedRegisterApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterApplication
    target = ApplicationTarget()
