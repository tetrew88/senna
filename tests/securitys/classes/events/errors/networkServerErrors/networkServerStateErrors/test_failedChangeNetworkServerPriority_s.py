"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkServerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkServerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkServerPriority
    target = NetworkServerTarget()
