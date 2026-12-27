"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedResetHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHostTimeToLive
    target = HostTarget()
