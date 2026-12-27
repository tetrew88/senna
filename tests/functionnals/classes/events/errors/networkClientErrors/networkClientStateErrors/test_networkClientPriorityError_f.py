"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientPriorityError
    target = NetworkClientTarget()
