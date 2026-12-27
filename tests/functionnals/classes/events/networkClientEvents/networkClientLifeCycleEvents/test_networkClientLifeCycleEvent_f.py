"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientLifeCycleEvent
    target = NetworkClientTarget()
