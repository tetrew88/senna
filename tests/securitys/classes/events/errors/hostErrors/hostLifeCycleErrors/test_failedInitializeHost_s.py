"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedInitializeHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeHost
    target = HostTarget()
