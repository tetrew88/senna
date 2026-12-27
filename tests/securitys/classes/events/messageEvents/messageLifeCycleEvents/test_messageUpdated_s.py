"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageUpdated
    target = MessageTarget()
