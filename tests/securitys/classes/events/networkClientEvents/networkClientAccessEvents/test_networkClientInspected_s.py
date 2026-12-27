"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientInspected
    target = NetworkClientTarget()
