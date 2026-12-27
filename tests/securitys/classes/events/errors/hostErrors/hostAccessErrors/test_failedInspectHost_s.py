"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedInspectHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectHost
    target = HostTarget()
