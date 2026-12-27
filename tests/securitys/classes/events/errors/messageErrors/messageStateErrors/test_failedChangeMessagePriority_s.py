"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessagePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMessagePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMessagePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMessagePriority
    target = MessageTarget()
