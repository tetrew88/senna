"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHostState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHostState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHostState
    target = HostTarget()
