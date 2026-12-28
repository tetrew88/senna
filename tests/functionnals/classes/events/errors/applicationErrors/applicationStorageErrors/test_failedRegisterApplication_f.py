"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedRegisterApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterApplication
    target = ApplicationTarget()
