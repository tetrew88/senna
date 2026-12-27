"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStateEvent
    target = NetworkClientTarget()
