"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientExpiredError
    target = NetworkClientTarget()
