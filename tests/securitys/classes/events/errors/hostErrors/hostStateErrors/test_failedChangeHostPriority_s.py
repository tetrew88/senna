"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHostPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHostPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHostPriority
    target = HostTarget()
