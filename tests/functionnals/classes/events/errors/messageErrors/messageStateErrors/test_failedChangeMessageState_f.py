"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessageState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMessageState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMessageState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMessageState
    target = MessageTarget()
