"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageAlreadyReceived_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageAlreadyReceived

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageAlreadyReceived
    target = MessageTarget()
