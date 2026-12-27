"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientLifeCycleError
    target = NetworkClientTarget()
