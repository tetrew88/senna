"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageRefused
    target = MessageTarget()
