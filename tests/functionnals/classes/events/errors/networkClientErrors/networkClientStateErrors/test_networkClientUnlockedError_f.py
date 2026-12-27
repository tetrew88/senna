"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientUnlockedError
    target = NetworkClientTarget()
