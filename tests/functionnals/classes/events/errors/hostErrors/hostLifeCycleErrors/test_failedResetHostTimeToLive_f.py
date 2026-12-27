"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedResetHostTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHostTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHostTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHostTimeToLive
    target = HostTarget()
