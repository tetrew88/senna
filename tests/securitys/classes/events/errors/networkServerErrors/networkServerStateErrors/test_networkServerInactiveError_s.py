"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerInactiveError
    target = NetworkServerTarget()
