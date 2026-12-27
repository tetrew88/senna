"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedActivateHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateHost
    target = HostTarget()
