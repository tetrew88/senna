"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageUnlockedError
    target = MessageTarget()
