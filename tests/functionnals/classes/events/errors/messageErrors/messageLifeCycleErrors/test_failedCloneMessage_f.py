"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedCloneMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneMessage
    target = MessageTarget()
