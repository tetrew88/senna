"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerError
    target = NetworkServerTarget()
