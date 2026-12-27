"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageReadOnlyError
    target = MessageTarget()
