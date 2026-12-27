"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageCreated
    target = MessageTarget()
