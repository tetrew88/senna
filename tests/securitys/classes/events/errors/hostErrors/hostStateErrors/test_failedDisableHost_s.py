"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedDisableHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableHost
    target = HostTarget()
