"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageInspected
    target = MessageTarget()
