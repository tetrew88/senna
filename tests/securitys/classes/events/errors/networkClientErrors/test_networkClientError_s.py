"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientError
    target = NetworkClientTarget()
