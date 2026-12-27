"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerUnlockedError
    target = NetworkServerTarget()
