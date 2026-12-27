"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientAccessError
    target = NetworkClientTarget()
