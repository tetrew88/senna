"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerLockedError
    target = NetworkServerTarget()
