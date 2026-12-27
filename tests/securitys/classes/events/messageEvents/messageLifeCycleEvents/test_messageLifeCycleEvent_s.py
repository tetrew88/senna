"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageLifeCycleEvent
    target = MessageTarget()
