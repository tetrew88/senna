"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedUnlockHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockHost
    target = HostTarget()
