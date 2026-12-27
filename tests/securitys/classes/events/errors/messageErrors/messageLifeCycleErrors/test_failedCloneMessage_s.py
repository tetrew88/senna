"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedCloneMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneMessage
    target = MessageTarget()
