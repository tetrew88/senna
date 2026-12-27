"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientUnlocked
    target = NetworkClientTarget()
