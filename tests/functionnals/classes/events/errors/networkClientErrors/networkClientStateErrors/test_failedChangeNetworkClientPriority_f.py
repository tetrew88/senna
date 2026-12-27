"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNetworkClientPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNetworkClientPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNetworkClientPriority
    target = NetworkClientTarget()
