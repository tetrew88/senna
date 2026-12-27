"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedActivateMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateMessage
    target = MessageTarget()
