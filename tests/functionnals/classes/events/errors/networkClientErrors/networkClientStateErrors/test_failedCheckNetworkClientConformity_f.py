"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedCheckNetworkClientConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkClientConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkClientConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkClientConformity
    target = NetworkClientTarget()
