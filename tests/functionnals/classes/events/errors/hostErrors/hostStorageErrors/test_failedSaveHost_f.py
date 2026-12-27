"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedSaveHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHost
    target = HostTarget()
