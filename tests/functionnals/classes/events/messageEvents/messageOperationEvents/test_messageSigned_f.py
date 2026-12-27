"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSigned import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSigned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSigned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSigned
    target = MessageTarget()
