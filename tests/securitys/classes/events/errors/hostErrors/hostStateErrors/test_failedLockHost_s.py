"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedLockHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockHost
    target = HostTarget()
