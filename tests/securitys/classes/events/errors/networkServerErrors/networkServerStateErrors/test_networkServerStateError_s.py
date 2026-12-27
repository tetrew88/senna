"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStateError
    target = NetworkServerTarget()
