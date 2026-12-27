"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientExpired
    target = NetworkClientTarget()
