"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientLifeCycleError
    target = NetworkClientTarget()
