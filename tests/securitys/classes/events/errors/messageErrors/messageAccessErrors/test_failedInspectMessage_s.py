"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedInspectMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectMessage
    target = MessageTarget()
