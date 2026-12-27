"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedCreateMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateMessage
    target = MessageTarget()
