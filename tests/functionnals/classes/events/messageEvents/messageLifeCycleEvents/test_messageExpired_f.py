"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageExpired
    target = MessageTarget()
