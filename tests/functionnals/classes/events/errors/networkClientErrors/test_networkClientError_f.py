"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientError
    target = NetworkClientTarget()
