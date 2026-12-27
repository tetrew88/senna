"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTimeToLiveUpdated
    target = MessageTarget()
