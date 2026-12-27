"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageError
    target = MessageTarget()
