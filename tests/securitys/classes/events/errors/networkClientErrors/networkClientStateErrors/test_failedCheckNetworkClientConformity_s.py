"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedCheckNetworkClientConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkClientConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkClientConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkClientConformity
    target = NetworkClientTarget()
