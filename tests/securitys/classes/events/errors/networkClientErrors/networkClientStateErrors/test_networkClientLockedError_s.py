"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientLockedError
    target = NetworkClientTarget()
