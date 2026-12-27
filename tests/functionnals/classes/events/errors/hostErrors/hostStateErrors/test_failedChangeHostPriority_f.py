"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedChangeHostPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHostPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHostPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHostPriority
    target = HostTarget()
