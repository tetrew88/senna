"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedInitializeMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeMessage
    target = MessageTarget()
