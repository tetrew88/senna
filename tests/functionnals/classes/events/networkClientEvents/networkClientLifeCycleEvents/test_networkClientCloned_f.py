"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientCloned
    target = NetworkClientTarget()
