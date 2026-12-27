"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSent
    target = MessageTarget()
