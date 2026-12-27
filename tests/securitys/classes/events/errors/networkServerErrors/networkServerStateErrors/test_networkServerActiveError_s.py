"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerActiveError
    target = NetworkServerTarget()
