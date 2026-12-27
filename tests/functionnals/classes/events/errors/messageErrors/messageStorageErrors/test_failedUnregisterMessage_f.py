"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedUnregisterMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterMessage
    target = MessageTarget()
