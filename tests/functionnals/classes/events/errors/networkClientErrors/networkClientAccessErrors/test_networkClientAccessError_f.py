"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientAccessError
    target = NetworkClientTarget()
