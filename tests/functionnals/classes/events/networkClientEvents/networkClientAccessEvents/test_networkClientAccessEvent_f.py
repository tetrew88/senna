"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientAccessEvent
    target = NetworkClientTarget()
