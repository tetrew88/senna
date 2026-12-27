"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessage
    target = MessageTarget()
