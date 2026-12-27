"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientExpiredError
    target = NetworkClientTarget()
