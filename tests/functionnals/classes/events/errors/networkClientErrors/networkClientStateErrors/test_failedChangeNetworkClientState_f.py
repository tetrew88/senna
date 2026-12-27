"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNetworkClientState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNetworkClientState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNetworkClientState
    target = NetworkClientTarget()
