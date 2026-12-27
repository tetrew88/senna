"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStateChanged
    target = NetworkClientTarget()
