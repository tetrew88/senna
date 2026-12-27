"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHostState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHostState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHostState
    target = HostTarget()
