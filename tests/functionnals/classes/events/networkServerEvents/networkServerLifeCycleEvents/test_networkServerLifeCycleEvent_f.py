"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerLifeCycleEvent
    target = NetworkServerTarget()
