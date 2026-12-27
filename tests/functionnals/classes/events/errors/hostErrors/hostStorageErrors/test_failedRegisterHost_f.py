"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedRegisterHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterHost
    target = HostTarget()
