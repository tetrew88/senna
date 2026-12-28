"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedUnregisterApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterApplication
    target = ApplicationTarget()
