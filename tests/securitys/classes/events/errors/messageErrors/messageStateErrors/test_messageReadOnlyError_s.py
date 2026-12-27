"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageReadOnlyError
    target = MessageTarget()
