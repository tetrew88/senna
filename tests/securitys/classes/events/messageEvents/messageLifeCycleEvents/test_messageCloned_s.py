"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageCloned
    target = MessageTarget()
