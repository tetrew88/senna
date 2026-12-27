"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientLocked
    target = NetworkClientTarget()
