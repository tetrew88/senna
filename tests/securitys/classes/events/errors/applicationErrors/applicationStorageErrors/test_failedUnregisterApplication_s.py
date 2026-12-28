"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedUnregisterApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterApplication
    target = ApplicationTarget()
