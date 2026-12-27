"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHostTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostTimeToLive
    target = HostTarget()
