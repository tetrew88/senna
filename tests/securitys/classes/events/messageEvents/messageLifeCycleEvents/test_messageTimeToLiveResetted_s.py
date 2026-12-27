"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTimeToLiveResetted
    target = MessageTarget()
