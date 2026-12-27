"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedCheckNetworkServerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkServerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkServerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkServerConformity
    target = NetworkServerTarget()
