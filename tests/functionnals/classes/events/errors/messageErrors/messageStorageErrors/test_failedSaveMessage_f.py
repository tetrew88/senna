"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedSaveMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveMessage
    target = MessageTarget()
