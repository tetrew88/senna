"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedLoadHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadHost
    target = HostTarget()
