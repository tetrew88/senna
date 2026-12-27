"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedLoadMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadMessage
    target = MessageTarget()
