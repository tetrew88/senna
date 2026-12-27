"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageActivated
    target = MessageTarget()
