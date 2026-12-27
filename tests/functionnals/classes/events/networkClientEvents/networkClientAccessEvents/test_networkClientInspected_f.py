"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientInspected
    target = NetworkClientTarget()
