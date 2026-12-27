"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageNotConform
    target = MessageTarget()
