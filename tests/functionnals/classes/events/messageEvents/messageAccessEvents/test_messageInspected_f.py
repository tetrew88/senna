"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageInspected
    target = MessageTarget()
