"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageDisabled
    target = MessageTarget()
