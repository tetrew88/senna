"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageExpiredError
    target = MessageTarget()
