"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageExpired
    target = MessageTarget()
