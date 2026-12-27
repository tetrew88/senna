"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedDisableMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableMessage
    target = MessageTarget()
