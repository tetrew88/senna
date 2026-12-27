"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientActiveError
    target = NetworkClientTarget()
