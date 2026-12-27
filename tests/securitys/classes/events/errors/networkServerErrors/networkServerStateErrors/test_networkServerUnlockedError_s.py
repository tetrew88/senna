"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerUnlockedError
    target = NetworkServerTarget()
