"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientLifeCycleEvent
    target = ServerClientTarget()
