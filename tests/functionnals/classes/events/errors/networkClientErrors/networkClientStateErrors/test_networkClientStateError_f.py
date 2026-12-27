"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStateError
    target = NetworkClientTarget()
