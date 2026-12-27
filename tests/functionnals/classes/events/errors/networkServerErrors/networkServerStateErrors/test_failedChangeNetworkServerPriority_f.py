"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNetworkServerPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNetworkServerPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNetworkServerPriority
    target = NetworkServerTarget()
