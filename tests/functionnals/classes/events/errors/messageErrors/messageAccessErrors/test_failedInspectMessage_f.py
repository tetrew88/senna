"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedInspectMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectMessage
    target = MessageTarget()
