"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedSaveHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveHost
    target = HostTarget()
