"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedInitializeMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeMessage
    target = MessageTarget()
