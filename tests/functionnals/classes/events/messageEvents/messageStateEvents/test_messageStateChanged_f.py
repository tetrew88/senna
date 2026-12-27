"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageStateChanged
    target = MessageTarget()
