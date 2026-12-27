"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStateError
    target = NetworkClientTarget()
