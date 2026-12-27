"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientActiveError
    target = NetworkClientTarget()
