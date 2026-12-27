"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageRefused
    target = MessageTarget()
