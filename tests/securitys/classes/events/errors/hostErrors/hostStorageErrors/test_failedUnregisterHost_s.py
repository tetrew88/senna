"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedUnregisterHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterHost
    target = HostTarget()
