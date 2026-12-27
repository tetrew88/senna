"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageError
    target = MessageTarget()
