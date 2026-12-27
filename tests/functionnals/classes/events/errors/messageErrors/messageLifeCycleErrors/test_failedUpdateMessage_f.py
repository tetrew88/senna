"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessage
    target = MessageTarget()
