"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostTimeToLive
    target = HostTarget()
