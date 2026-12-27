"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedLoadMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadMessage
    target = MessageTarget()
