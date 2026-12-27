"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientUnlockedError
    target = NetworkClientTarget()
