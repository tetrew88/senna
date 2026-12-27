"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedUnregisterHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHost
    target = HostTarget()
