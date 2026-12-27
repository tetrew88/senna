"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedRegisterHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterHost
    target = HostTarget()
