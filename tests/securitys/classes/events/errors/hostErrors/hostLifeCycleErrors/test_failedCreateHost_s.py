"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCreateHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateHost
    target = HostTarget()
