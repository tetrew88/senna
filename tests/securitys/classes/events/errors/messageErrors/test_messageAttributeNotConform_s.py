"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageAttributeNotConform
    target = MessageTarget()
