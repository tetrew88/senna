"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedUnregisterMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterMessage
    target = MessageTarget()
