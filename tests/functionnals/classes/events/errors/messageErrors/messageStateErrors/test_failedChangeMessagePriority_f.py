"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessagePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMessagePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMessagePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMessagePriority
    target = MessageTarget()
