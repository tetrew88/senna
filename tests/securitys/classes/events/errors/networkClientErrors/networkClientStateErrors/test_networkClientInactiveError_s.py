"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientInactiveError
    target = NetworkClientTarget()
