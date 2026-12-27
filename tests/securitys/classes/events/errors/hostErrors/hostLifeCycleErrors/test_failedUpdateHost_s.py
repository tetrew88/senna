"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHost
    target = HostTarget()
