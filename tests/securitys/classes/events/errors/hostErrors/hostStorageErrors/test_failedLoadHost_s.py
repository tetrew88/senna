"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedLoadHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHost
    target = HostTarget()
