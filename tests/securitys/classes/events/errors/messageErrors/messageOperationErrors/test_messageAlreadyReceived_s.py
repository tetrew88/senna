"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageAlreadyReceived_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageAlreadyReceived

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageAlreadyReceived
    target = MessageTarget()
