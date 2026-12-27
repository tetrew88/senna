"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageConformityChecked
    target = MessageTarget()
