"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTimeToLiveUpdated
    target = MessageTarget()
