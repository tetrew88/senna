"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientInitialized
    target = NetworkClientTarget()
