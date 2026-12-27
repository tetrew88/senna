"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageLifeCycleEvent
    target = MessageTarget()
