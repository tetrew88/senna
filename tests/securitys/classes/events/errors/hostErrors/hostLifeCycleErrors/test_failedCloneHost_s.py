"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCloneHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneHost
    target = HostTarget()
