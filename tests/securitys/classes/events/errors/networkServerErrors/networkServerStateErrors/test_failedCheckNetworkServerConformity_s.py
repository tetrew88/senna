"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedCheckNetworkServerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkServerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkServerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkServerConformity
    target = NetworkServerTarget()
