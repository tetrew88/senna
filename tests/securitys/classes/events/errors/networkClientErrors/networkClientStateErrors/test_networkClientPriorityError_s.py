"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientPriorityError
    target = NetworkClientTarget()
