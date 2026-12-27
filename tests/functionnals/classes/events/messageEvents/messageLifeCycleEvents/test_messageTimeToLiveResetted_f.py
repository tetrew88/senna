"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTimeToLiveResetted
    target = MessageTarget()
