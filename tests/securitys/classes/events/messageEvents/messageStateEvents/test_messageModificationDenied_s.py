"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageModificationDenied
    target = MessageTarget()
