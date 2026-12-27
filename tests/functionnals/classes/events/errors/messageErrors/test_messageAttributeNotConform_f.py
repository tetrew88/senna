"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageAttributeNotConform
    target = MessageTarget()
